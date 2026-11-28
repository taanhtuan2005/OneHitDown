# -*- coding: utf-8 -*-
"""Sinh GDD Man 5 -> Docs/design5.docx (<= 10 trang)."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import gdd_base as G
from gdd_base import (doc, P, H1, H2, B, T, CODE, NOTE, PB, CONCEPT, OUT_DOCX,
                      INK, PINK, DEEP, GREY, WHITE)
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

# =====================================================================
# TRANG BIA
# =====================================================================
P('TRƯỜNG ĐẠI HỌC THUỶ LỢI · KHOA CÔNG NGHỆ THÔNG TIN', 9.5, True, color=GREY,
  align=WD_ALIGN_PARAGRAPH.CENTER, after=0)
P('ĐỒ ÁN MÔN HỌC “THIẾT KẾ VÀ PHÁT TRIỂN TRÒ CHƠI” — NHÓM 505', 9, color=GREY,
  align=WD_ALIGN_PARAGRAPH.CENTER, after=14)
P('GAME DESIGN DOCUMENT', 10, True, color=GREY,
  align=WD_ALIGN_PARAGRAPH.CENTER, after=1)
P('MÀN CHƠI 5', 24, True, color=PINK, align=WD_ALIGN_PARAGRAPH.CENTER, after=0)
P('LÕI ĐỀN THỜ VUA CỔ ĐẠI', 18, True, color=INK,
  align=WD_ALIGN_PARAGRAPH.CENTER, after=0)
P('The Chaos Core Nexus', 11, italic=True, color=GREY,
  align=WD_ALIGN_PARAGRAPH.CENTER, after=8)

if os.path.exists(CONCEPT):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    p.add_run().add_picture(CONCEPT, width=Cm(15.4))
    P('Hình 0 — Concept Màn 5 (nguồn: báo cáo đồ án nhóm 505). Nền hồng, hai con lắc gai, '
      'bệ one-way vàng, chuỗi sàn sập, Cổng Thần cuối màn với nhãn [OPEN 3/3].',
      7.8, italic=True, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER, after=6)

P('Tài liệu chỉ dùng tài nguyên đã có trong thư mục Assets/ của dự án. Không sinh mới, '
  'không lấy từ ngoài.', 8.4, italic=True, color=GREY,
  align=WD_ALIGN_PARAGRAPH.CENTER, after=0)

PB()
# =====================================================================
# MUC LUC + §1
# =====================================================================
H1('Mục lục và tổng quan', '§1')
toc = [
    ('§2', 'Ràng buộc tài nguyên', 'mọi thứ lấy từ Assets/ — danh sách đầy đủ'),
    ('§3', 'Sơ đồ tổng thể', 'bản đồ 200 unit, 6 chặng A–F, cao độ từng tầng'),
    ('§4', 'Chi tiết từng chặng', 'từng khối đá, từng bẫy, từng toạ độ'),
    ('§5', 'Ba Cổ Vật Dứa', 'vị trí, cách lấy, bỏ lỡ thì sao'),
    ('§6', 'Bẫy bất ngờ & đường cong ức chế', '5 bẫy nguỵ trang + Ác Mộng Quay Đầu'),
    ('§7', 'Kỹ thuật Đu Dây Không Gian Mở', 'cơ chế Co-op đặc trưng'),
    ('§8', 'Bảng cân bằng số liệu', 'kiểm chứng mọi khoảng cách và thời gian'),
    ('§9', 'HUD, Camera & Âm thanh', 'cái gì hiện ở đâu, tiếng gì kêu khi nào'),
    ('§10', 'Hướng dẫn dựng trong Unity', 'từng bước cho dev mới'),
    ('§11', 'Checklist nghiệm thu', '12 điểm kiểm tra trước khi nộp'),
    ('§12', 'Phụ lục A — Bảng toạ độ', 'copy-paste được vào Inspector'),
]
for num, title, desc in toc:
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_after = Pt(1)
    pf.left_indent = Cm(0.5)
    pf.first_line_indent = Cm(-0.5)
    r = p.add_run(num + '   ')
    r.font.size = Pt(9.6)
    r.bold = True
    r.font.color.rgb = PINK
    r2 = p.add_run(title)
    r2.font.size = Pt(9.6)
    r2.bold = True
    r3 = p.add_run('   —   ' + desc)
    r3.font.size = Pt(8.6)
    r3.font.color.rgb = GREY

P()
P('Màn 5 là màn cuối của ONE HIT DOWN. Bốn màn trước dạy từng nhóm bẫy riêng lẻ: Màn 1 dạy '
  'bẫy cơ bản và nhịp Nhảy Đôi, Màn 2 dạy bẫy di động và căn thời điểm, Màn 3 dạy địa hình '
  'trơn trượt, Màn 4 dạy bẫy rơi từ trần và luồng gió. Màn 5 không dạy thêm cơ chế mới nào '
  '— nó bắt người chơi dùng tất cả những gì đã học, cùng lúc, dưới áp lực không thể rút lui.',
  9.8, first=0.5)
P('Đây là màn duy nhất mà mặt sàn phía sau người chơi biến mất vĩnh viễn. Mỗi bước tiến là '
  'một quyết định không hoàn tác được. Đó là lý do màn được xếp độ khó 5/5.', 9.8, first=0.5)

H2('1.1  Ba mục tiêu thiết kế')
B('Không có một dòng chữ hướng dẫn nào trong màn. Mỗi cơ chế được giới thiệu ở dạng an toàn '
  'trước (chặng A), rồi mới bị trừng phạt ở chặng E. Người chơi học bằng cách chết và ghi '
  'nhớ, không học bằng cách đọc.', 'DẠY BẰNG ĐỘ KHÓ, KHÔNG BẰNG HƯỚNG DẪN. ')
B('Sàn sập vĩnh viễn khiến mỗi bước tiến là một canh bạc. Người chơi không chết vì tay '
  'chậm — họ chết vì đã đi quá xa mà chưa lấy đủ Cổ Vật.', 'TẠO CẢM GIÁC MẤT MÁT. ')
B('Chặng cuối bắt buộc hai người phối hợp qua SoulTether: một người làm trụ, một người đu '
  'dây. Chơi 1P vẫn qua được nhưng biên an toàn rất hẹp — đây là chỗ chế độ Co-op thực sự '
  'có ý nghĩa, không chỉ là chia đôi màn chơi.', 'BIẾN CO-OP THÀNH CÔNG CỤ. ')

H2('1.2  Thông số định danh')
T(['Thuộc tính', 'Giá trị', 'Ghi chú'], [
    ['Tên màn', 'LÕI ĐỀN THỜ VUA CỔ ĐẠI', 'Level 5: The Chaos Core Nexus'],
    ['File Scene', 'Assets/Scenes/Level_05.unity', 'Người 5 phụ trách'],
    ['Phông nền', 'Art/02_MoiTruong/PA1_Background/Pink.png', 'Hồng ma ảo huyền bí'],
    ['Thời lượng', '105 – 120 giây', 'Chạy liền 200 unit = 25 s; thực tế có dừng chờ + chết lại'],
    ['Độ khó', '5 / 5', 'Cao nhất trong 5 màn'],
    ['Cổ Vật chính', 'Pineapple (Dứa) × 3', 'countsAsRelic = true, score 100'],
    ['Quả thưởng phụ', 'Melon × 1, Strawberry × 1', 'countsAsRelic = false'],
    ['Nhạc nền', 'bgm_level5_chaos_nexus.ogg', 'Chiptune tốc độ cao'],
    ['Số chặng', '6 (A → F)', 'A–B làm quen, C–D tăng tốc, E–F cao trào'],
    ['Chiều dài', '200 unit (X 0 → 200)', '1 unit = 16 px = 1 ô gạch (PPU 16)'],
], [3.0, 6.4, 7.8])

H2('1.3  Cảm xúc mục tiêu theo nhịp màn')
T(['Chặng', 'Người chơi cảm thấy gì', 'Cách màn tạo ra cảm giác đó'], [
    ['A', 'Tự tin — “dễ mà”', 'Một con lắc chậm, hố hẹp 2 unit, không có gì đe doạ'],
    ['B', 'Bất ngờ — “ơ, hai con?”', 'Hai con lắc ngược pha quét kín hành lang, nhưng chỉ sượt đầu'],
    ['C', 'Lo lắng — “sàn đâu rồi?”', 'Năm bệ sụp vĩnh viễn bắc qua vực 20 unit'],
    ['D', 'Ngộp thở — “nhiều quá”', 'Cưa + gai + trần thấp, không có chỗ nghỉ'],
    ['E', 'Tuyệt vọng — “mất rồi”', 'Mười hai bệ sụp liên hoàn, không thể quay lại'],
    ['F', 'Vỡ oà — “qua rồi!”', 'Cổng Thần mở, confetti, nhạc hiệu chiến thắng'],
], [1.5, 5.4, 10.3])


# =====================================================================
# §2
# =====================================================================
H1('Ràng buộc tài nguyên', '§2')
P('Toàn bộ nội dung dưới đây đã tồn tại trong Assets/. Không có asset nào cần sinh thêm. '
  'Cột “Dùng ở” chỉ rõ chặng sử dụng.', 9.8, first=0.5)
T(['Loại', 'Đường dẫn trong Assets/', 'Dùng ở', 'Ghi chú'], [
    ['Bẫy', 'Prefabs/SpikedBall.prefab', 'A, B', 'SpikedBallPendulum · Tag Hazard · Layer 10'],
    ['Bẫy', 'Prefabs/Saw.prefab', 'C, D, F', 'SawSpinner · CircleCollider2D bán kính 1.05'],
    ['Bẫy', 'Prefabs/Spikes.prefab', 'A, D, E', 'Tag Hazard · trigger · size (0.8 × 0.5)'],
    ['Bẫy', 'Prefabs/RockHead.prefab', 'D', 'RockHeadTrap · collider 2.4 × 2.4'],
    ['Bẫy', 'Prefabs/SpikeHead.prefab', 'D', 'SpikeHeadTrap · collider 2.8 × 2.8'],
    ['Bẫy', 'Prefabs/FireTrap.prefab', 'C, E', 'FireTrap · tắt 2 s / cảnh báo 0.35 s / bật 1 s'],
    ['Bẫy', 'Prefabs/Traps/FallingPlatform.prefab', 'C, E', 'isPermanentInRun = true · rung 0.4 s'],
    ['Cơ quan', 'Prefabs/Traps/ArrowBooster.prefab', 'E, F', 'boostForce 14 · hồi Nhảy Đôi'],
    ['Cơ quan', 'Prefabs/Traps/Trampoline.prefab', 'C', 'bounceForce 20'],
    ['Cơ quan', 'Prefabs/MovingPlatform.prefab', 'C', 'moveOffset (0, 2.5) · moveSpeed 2'],
    ['Cổ Vật', 'Prefabs/Fruit_Pineapple.prefab', 'A, C, F', 'fruitType Pineapple (4)'],
    ['Quả thưởng', 'Prefabs/Fruit_Melon.prefab', 'B', 'phải set countsAsRelic = false'],
    ['Quả thưởng', 'Prefabs/Fruit_Strawberry.prefab', 'D', 'phải set countsAsRelic = false'],
    ['Cổng', 'Prefabs/ExitGate.prefab', 'F', 'ExitGate · TMP_Text StatusText'],
    ['Xuất phát', 'Prefabs/LevelStart.prefab', 'A', 'P1SpawnPoint / P2SpawnPoint'],
    ['Rig M5', 'Prefabs/CoreRig.prefab', 'Toàn màn', 'Canvas + EventSystem + HUD + Pause + Iris + GameManager + AudioManager'],
    ['Dây xích', 'Prefabs/SoulTether.prefab', 'F', 'maxDistance 4.0 unit'],
    ['Âm thanh', 'Prefabs/AudioManager.prefab', 'Toàn màn', '6 BGM + 383 SFX'],
    ['Địa hình', 'Art/02_MoiTruong/PA1_Terrain/Terrain (16x16).png', 'Toàn màn', 'sprite _StoneBlock (9-slice, border 16)'],
    ['Nền', 'Art/02_MoiTruong/PA1_Background/Pink.png', 'Toàn màn', 'sortingOrder −10'],
    ['Font', 'Art/08_Font/VT323/VT323-Regular.ttf', 'HUD', 'font cho uGUI Text'],
    ['Icon HUD', 'Art/04_VatPham_dungOrkhong/PA1_Items/Fruits/Pineapple.png', 'HUD', 'icon Cổ Vật góc trái'],
    ['Nút HUD', 'Art/05_GiaoDien/PA1_Menu/Buttons/Restart.png', 'HUD', '21 × 22 px'],
    ['Nút HUD', 'Art/05_GiaoDien/Kenney_GameIcons/UI/PNG/White/2x/pause.png', 'HUD', '2 sprite pause_0 / pause_1'],
    ['Hiệu ứng', 'Art/07_HieuUng/PA1_Other/Transition.png', 'F', '44 × 44 px · sprite Transition_0'],
], [1.9, 7.6, 1.7, 6.0], font=7.4)
NOTE('Nếu một asset không có trong bảng này thì KHÔNG được dùng. Không thêm package, không '
     'tải asset ngoài, không tự vẽ sprite mới.', 'QUY TẮC CỨNG')


# =====================================================================
# §3
# =====================================================================
H1('Sơ đồ tổng thể', '§3')
P('Màn dài 200 unit theo trục X, cao tối đa 16 unit. Mặt sàn chính ở Y = 4.0. Gờ Cổng Thần '
  'ở chặng F nâng lên Y = 6.0. Hình dưới vẽ đúng tỉ lệ: một ô lưới nhỏ tương ứng 2 unit.', 9.8, first=0.5)

MAP_PNG = r'C:\Users\Window 11\AppData\Local\Temp\ohd_gdd5\map_level5.png'
if os.path.exists(MAP_PNG):
    _p = doc.add_paragraph()
    _p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _p.paragraph_format.space_before = Pt(3)
    _p.paragraph_format.space_after = Pt(2)
    _p.add_run().add_picture(MAP_PNG, width=Cm(17.4))
    P('Hình 1 — Sơ đồ tổng thể Màn 5. Đường gạch ngang là độ cao đầu nhân vật khi đứng trên sàn '
      '(Y = 5.55). Con lắc 01 hạ xuống dưới đường này nên giết được; con lắc 02 và 03 dừng trên '
      'đường này nên chỉ sượt qua.', 7.8, italic=True, color=GREY,
      align=WD_ALIGN_PARAGRAPH.CENTER, after=5)

P('Chú giải chi tiết:', 9.4, True, before=2, after=1)
legend = [
    ('#', 'Thềm đá đặc — mặt trên Y = 4 (BoxCollider2D, Layer Ground = 8)'),
    ('%', 'Bệ sụp vĩnh viễn (FallingPlatform, isPermanentInRun = true)'),
    ('~', 'Vực / Hố Tử Thần — rơi xuống là chết (KillZone)'),
    ('=', 'Trần đá ở Y = 15, hoặc bệ One-Way vàng ở Y = 5.4'),
    ('o', 'Trục treo con lắc gai (SpikedBall) — màn có 3 con'),
    ('H', 'Con lắc 01 hạ tới Y = 4.70 — GIẾT được người đứng yên'),
    ('|', 'Con lắc 02 và 03 chỉ xuống Y = 6.20 — sượt qua đầu, KHÔNG giết'),
    ('T', 'Trần thấp chặng D (đáy Y = 8) — tước cả Nhảy Đơn lẫn Nhảy Đôi'),
    ('123', 'Ba quả Dứa — Cổ Vật bắt buộc, đủ 3/3 mới mở Cổng'),
    ('^', 'Hàng gai (Spikes) — Tag Hazard, isTrigger'),
    ('@', 'Cưa xoay (Saw) — CircleCollider2D bán kính 1.05'),
    ('>', 'Bong bóng Mũi Tên Đẩy Khí (ArrowBooster) — van xả cứu hộ'),
    ('E', 'Cổng Thần (ExitGate) — mở khi đủ 3/3 Dứa'),
]
for sym, desc in legend:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.7)
    p.paragraph_format.space_after = Pt(0.5)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(sym + '   ')
    r.font.name = 'Consolas'
    r.font.size = Pt(9.0)
    r.bold = True
    r.font.color.rgb = PINK
    r2 = p.add_run(desc)
    r2.font.size = Pt(8.8)

H2('3.1  Sáu chặng')
T(['Chặng', 'Tên', 'X', 'Dài', 'Vai trò', 'Bẫy xuất hiện'], [
    ['A', 'Cổng Vào Đền', '0 – 36', '36', 'Làm quen: con lắc chậm + hố 2 unit', 'SpikedBall × 1, Spikes'],
    ['B', 'Sảnh Con Lắc', '36 – 64', '28', 'Dạy con lắc đôi ngược pha', 'SpikedBall × 2'],
    ['C', 'Cầu Bệ Sụp Vực', '64 – 100', '36', 'Dạy bệ sụp vĩnh viễn', 'FallingPlatform × 5, Saw, Trampoline, MovingPlatform, FireTrap'],
    ['D', 'Hành Lang Gai & Cưa', '100 – 130', '30', 'Bộ lọc kỹ năng thuần tuý', 'Saw × 3, Spikes × 2 hàng, RockHead, SpikeHead'],
    ['E', 'Chuỗi Sàn Sập', '130 – 176', '46', 'Ác Mộng Quay Đầu', 'FallingPlatform × 12, ArrowBooster × 3, Spikes'],
    ['F', 'Cổng Thần & Đu Dây', '176 – 200', '24', 'Cao trào Co-op', 'Saw × 1, ArrowBooster, ExitGate'],
], [1.2, 3.2, 1.9, 0.9, 4.2, 5.8], font=7.4)

H2('3.2  Cao độ các tầng')
T(['Mốc', 'Cao độ Y', 'Ý nghĩa'], [
    ['Đáy vực', '1.0', 'Đáy giả — KillZone ở Y 1.5, chạm là chết'],
    ['Mặt sàn chính', '4.0', 'Mặt trên của mọi thềm đá và bệ sụp'],
    ['Đầu nhân vật đứng trên sàn', '5.55', 'Thân cao 1.55 unit (collider 0.85 × 1.55)'],
    ['Mặt bệ sụp chặng C', '5.06', 'Tâm bệ Y = 4.75, nửa chiều cao 0.3125'],
    ['Mặt bệ sụp chặng E', '4.31', 'Tâm bệ Y = 4.00, nửa chiều cao 0.3125'],
    ['Bệ One-Way vàng', '5.4', 'Chặng E, bắc qua hố cuối'],
    ['Mặt gờ Cổng Thần', '6.0', 'Chặng F'],
    ['Đáy trần thấp chặng D', '8.0', 'Trần Y = 9.0 cao 2 → chặn Nhảy Đôi'],
    ['Trần đá', '15.0 – 16.0', 'Trục treo con lắc gắn ở đáy trần'],
], [5.0, 2.4, 9.8])

