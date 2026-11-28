import re, sys, io

path = sys.argv[1]
txt = io.open(path, encoding='utf-8').read()
docs = re.split(r'^--- !u!(\d+) &(\d+).*$', txt, flags=re.M)
# docs: [pre, class, id, body, class, id, body, ...]
entries = {}
for i in range(1, len(docs), 3):
    cls = docs[i]; fid = docs[i+1]; body = docs[i+2]
    entries[fid] = (cls, body)

names = {}
texts = {}
transforms = {}
for fid, (cls, body) in entries.items():
    if cls == '1':
        m = re.search(r'm_Name: (.*)', body)
        names[fid] = m.group(1).strip() if m else ''
    if 'm_text:' in body or 'm_Text:' in body:
        m = re.search(r'm_text: ?(.*)|m_Text: ?(.*)', body)
        if m:
            val = (m.group(1) or m.group(2) or '').strip()
            texts[fid] = val
    if cls in ('4', '224'):
        g = re.search(r'm_GameObject: \{fileID: (\d+)\}', body)
        f = re.search(r'm_Father: \{fileID: (\d+)\}', body)
        ch = re.search(r'm_Children:\n((?:  - \{fileID: \d+\}\n)*)', body)
        kids = re.findall(r'fileID: (\d+)', ch.group(1)) if ch else []
        transforms[fid] = (g.group(1) if g else None, f.group(1) if f else None, kids)

# map transform -> component texts
comp_text = {}
for fid, (cls, body) in entries.items():
    g = re.search(r'm_GameObject: \{fileID: (\d+)\}', body)
    if g and fid in texts:
        comp_text.setdefault(g.group(1), []).append(texts[fid])

# build name for each gameobject via its transform children names
def go_name(gid):
    return names.get(gid, '?')

# find root transforms (father 0) and print tree with texts
children_by_father = {}
for tfid, (g, f, kids) in transforms.items():
    children_by_father.setdefault(f, []).append(tfid)

def walk(tfid, depth):
    g, f, kids = transforms[tfid]
    nm = go_name(g) if g else '?'
    t = comp_text.get(g, [])
    if nm or t:
        print('  ' * depth + (nm or '') + (('  TEXT=' + t[0][:90]) if t else ''))
    for k in kids:
        if k in transforms:
            walk(k, depth + 1)

for tfid, (g, f, kids) in transforms.items():
    if f == '0' and g and names.get(g, '').startswith(('Canvas', 'Main Camera')):
        walk(tfid, 0)
        print('-----')
