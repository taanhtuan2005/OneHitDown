# -*- coding: utf-8 -*-
"""GDD Man 5 — phan 3: §5 den §12."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import gdd_base as G
from gdd_base import (doc, P, H1, H2, B, T, CODE, NOTE, PB,
                      INK, PINK, DEEP, GREY, WHITE)
from docx.shared import Pt, Cm

# =====================================================================
# §5
# =====================================================================
H1('Ba Cổ Vật Dứa', '§5')
P('Màn 5 có đúng ba quả Dứa. Đủ cả ba thì Cổng Thần mở. Thiếu một quả thì cổng khoá vĩnh '
  'viễn và người chơi buộc phải bấm R chơi lại từ đầu màn — vì mọi bệ sụp đã biến mất.', 9.8, first=0.5)
T(['Cổ Vật', 'Toạ độ', 'Cách lấy', 'Bỏ lỡ thì sao'], [
    ['Dứa 1 — Tâm Con Lắc', '(21.0, 6.20)', 'Đứng ở mép trái hố (X = 14), chờ quả cầu đi sang phải rồi chạy theo sau, nhảy lên chạm Dứa khi cầu đã qua X = 25.', 'Quay lại được bằng phím R hoặc bằng cách nhảy ngược (hố chỉ 2 unit).'],
    ['Dứa 2 — Bệ Sụp Vực', '(76.1, 6.80)', 'Nhảy lên bệ P2 (X = 76.1), bệ rung 0.4 s rồi sụp. Phải nhảy lên, chạm Dứa, rồi nhảy tiếp sang P3 trong cùng 0.4 s đó.', 'KHÔNG quay lại được. Đây là điểm ức chế chính của màn.'],
    ['Dứa 3 — Trước Cổng Thần', '(179.5, 8.60)', 'Từ mép gờ cổng (182, 6.0) nhảy sang trái. Co-op: P2 ghì làm trụ, P1 đu dây vào. 1P: nhảy đơn sang rồi Nhảy Đôi quay về.', 'Quay lại được bằng Đu Dây hoặc bằng ArrowBooster ở (177.5, 6.4).'],
], [3.0, 2.2, 6.4, 5.2], font=7.4)
P()
P('Hai quả thưởng phụ nằm ngoài đường chính, không ảnh hưởng tới việc mở cổng:', 9.8, first=0.5)
B('Dưa Gang (Melon) tại (50.0, 6.50) — trên đảo nghỉ giữa hai con lắc chặng B. Phải set '
  'countsAsRelic = false, nếu để mặc định thì sẽ tính thành Cổ Vật và làm hỏng bộ đếm [x/3].',
  'QUẢ THƯỞNG 1: ')
B('Dâu Tây (Strawberry) tại (117.0, 6.00) — trong hành lang trần thấp chặng D. Cũng phải set '
  'countsAsRelic = false. Quả này khó lấy vì trần chỉ còn 2.45 unit khoảng trống.', 'QUẢ THƯỞNG 2: ')
NOTE('Prefab Fruit_Melon và Fruit_Strawberry trong Assets/Prefabs/ đang có countsAsRelic = 1. '
     'Khi đặt vào Scene PHẢI đổi thành false. Nếu quên, HUD sẽ hiện [4/3] hoặc [5/3] và Cổng '
     'Thần mở sai thời điểm.', 'LỖI THƯỜNG GẶP')


# =====================================================================
# §6
# =====================================================================
H1('Bẫy bất ngờ và đường cong ức chế', '§6')
P('Màn 5 có hai loại bẫy: bẫy hiện (người chơi nhìn thấy và hiểu ngay) và bẫy ẩn (trông như '
  'vật thể vô hại hoặc trông như trợ giúp). Tỉ lệ 7 hiện / 5 ẩn.', 9.8, first=0.5)

H2('6.1  Năm bẫy nguỵ trang')
T(['#', 'Tên bẫy', 'Vị trí', 'Nguỵ trang bằng cách nào', 'Hậu quả'], [
    ['1', 'Bệ Sụp Giả Trang', '5 bệ chặng C + 12 bệ chặng E', 'FallingPlatform dùng đúng sprite gạch teal _StoneBlock giống hệt thềm đá thật. Không có viền, không có màu cảnh báo.', 'Đứng 0.4 s là sụp vĩnh viễn, mất đường về.'],
    ['2', 'Cầu Gai Treo Khuất', 'SpikedBall_01 ở (21, 15)', 'Trục treo nằm ngoài khung hình khi camera ở Y thấp. Chỉ hiện khi đã nhảy lên cao.', 'Người chơi chạy vào vùng quét mà không biết có bẫy phía trên.'],
    ['3', 'Cưa Đón Điểm Rơi', 'Saw chặng C ở (89, 7.5)', 'Cưa đặt đúng toạ độ tiếp đất của cú nhảy bắt buộc từ bệ P5 sang thềm cuối.', 'Nhảy đúng kỹ thuật vẫn chết vì rơi trúng cưa.'],
    ['4', 'Mũi Tên Phản Chủ', 'ArrowBooster chặng E hướng (1, 0.4)', 'Trông giống bệ phóng trợ giúp, nhưng hướng chếch lên phải — đẩy người chơi vào bãi gai ở X = 158.', 'Tưởng được cứu, hoá ra bị bắn vào chỗ chết.'],
    ['5', 'Sàn Sập Sau Lưng', 'Bệ E01 và E12', 'Bệ đầu và bệ cuối sụp ngay khi rời chân, không có 0.4 s rung như các bệ giữa.', 'Đường về bị cắt trước khi người chơi kịp nhận ra.'],
], [0.7, 3.2, 3.5, 5.6, 4.6], font=7.2)

H2('6.2  Đường cong ức chế')
P('Màn chơi tăng áp lực theo ba tầng, mỗi tầng có một cơ chế xoa dịu đi kèm để người chơi '
  'không bỏ cuộc.', 9.8, first=0.5)
T(['Tầng', 'Chặng', 'Cảm giác', 'Cường độ', 'Cơ chế xoa dịu'], [
    ['1 — Khó chịu nhẹ', 'A, B', '“Canh nhịp sai thôi, làm lại được”', '2/5', 'Hồi sinh tức thì 0.18 s · chặng ngắn · hố hẹp 2 unit'],
    ['2 — Ức chế vừa', 'C, D', '“Sàn đâu rồi, mất rồi”', '3/5', 'HUD [x/3] luôn hiện · biển chỉ dẫn vàng kim ở mỗi chặng'],
    ['3 — Cao trào', 'E, F', '“Không thể quay lại được nữa”', '5/5', 'Đu Dây · phím R tức thì · ba bong bóng Mũi Tên cứu hộ'],
], [3.0, 1.3, 4.6, 1.4, 6.5], font=7.4)

H2('6.3  Vì sao không dùng cơ chế “chết là mất hết”')
P('Màn 5 khó nhưng KHÔNG phạt bằng cách xoá tiến trình. Chết thì hồi sinh sau 0.18 giây tại '
  'điểm xuất phát, Cổ Vật đã nhặt vẫn được giữ, đồng hồ vẫn chạy tiếp. Chỉ có bệ sụp là mất. '
  'Đây là ranh giới có chủ đích: màn tạo áp lực bằng không gian, không bằng thời gian.', 9.8, first=0.5)


# =====================================================================
# §7
# =====================================================================
H1('Kỹ thuật Đu Dây Không Gian Mở', '§7')
P('SoulTether là cơ chế đặc trưng nhất của dự án và chỉ thực sự cần dùng ở chặng F màn 5. Hai '
  'nhân vật nối với nhau bằng một sợi dây dài tối đa 4.0 unit.', 9.8, first=0.5)
T(['Thông số', 'Giá trị', 'Ý nghĩa'], [
    ['maxDistance', '4.0 unit', 'Dây căng tối đa 64 px = 4 ô gạch'],
    ['safeColor', 'Cyan', 'Dưới 3.0 unit — dây bình thường'],
    ['tensionColor', 'Vàng cam', 'Từ 3.0 đến 3.75 unit — dây bắt đầu kéo'],
    ['criticalColor', 'Đỏ + tia lửa', 'Từ 3.75 unit trở lên — sắp đứt'],
    ['pullStiffness', '12.0', 'Độ cứng lực kéo đàn hồi'],
    ['warningInterval', '0.5 s', 'Nhịp phát tiếng cảnh báo zapThreeToneUp'],
], [3.6, 3.2, 10.0])
P()
P('Cách thực hiện Đu Dây chuẩn ở chặng F, viết cho dev:', 9.8, True, first=0.5, after=1)
steps = [
    ('Bước 1', 'P2 đứng ở mép gờ cổng, giữ phím đi ngược chiều (ghì chân). P2 trở thành trụ.'),
    ('Bước 2', 'P1 chạy ra mép gờ rồi nhảy sang trái về phía Cổ Vật 3.'),
    ('Bước 3', 'Khi P1 chạm Cổ Vật, dây căng lên 3.61 unit — vùng vàng cam.'),
    ('Bước 4', 'P1 dùng Nhảy Đôi ngay lập tức. Lực căng dây cộng với lực nhảy đẩy P1 ngược về gờ.'),
    ('Bước 5', 'P2 thả phím, cả hai tiếp tục đi vào Cổng Thần.'),
]
for label, text in steps:
    B(text, label + ': ')
P()
NOTE('Nếu P2 không ghì chân, cả hai cùng bị kéo về phía vực và cùng chết. Đây là lý do màn 5 '
     'được xếp là màn Co-op thực sự — không phải chia đôi màn chơi mà là phụ thuộc lẫn nhau.',
     'ĐIỀU KIỆN SỐNG CÒN')
P('Chơi 1P vẫn qua được: nhảy đơn sang trái, chạm Cổ Vật ở Y = 9.17, rồi Nhảy Đôi quay về. '
  'Cửa sổ thành công khoảng 0.31 giây. Đây là lựa chọn có chủ đích — người chơi đơn vẫn phá '
  'đảo được nhưng phải trả giá bằng độ chính xác.', 9.8, first=0.5)


# =====================================================================
# §8
# =====================================================================
H1('Bảng cân bằng số liệu', '§8')
P('Toàn bộ số dưới đây tính từ thông số thật trong PlayerController.cs (moveSpeed 8, jumpForce '
  '15.5, doubleJumpForce 13.5, gravityScale 3.5) chứ không phải ước lượng.', 9.8, first=0.5)
T(['Đại lượng', 'Giá trị', 'Ghi chú'], [
    ['Nhảy đơn — cao', '3.50 unit', 'Tính từ v²/2g với v = 15.5, g = 3.5 × 9.81'],
    ['Nhảy đơn — xa', '7.22 unit', 'Thời gian bay 0.90 s × moveSpeed 8'],
    ['Nhảy đôi — cao', '6.15 unit', 'Cộng dồn hai lần nhảy'],
    ['Nhảy đôi — xa', '9.60 unit', 'Ước lượng có đà'],
    ['Hố tối đa an toàn', '6.0 unit', 'Biên 1.22 so với tầm nhảy đơn'],
    ['Chiều dài dây', '4.00 unit', 'Bán kính văng khi đu dây'],
    ['Thân nhân vật', '1.55 unit', 'Collider 0.85 × 1.55, chân ở Y gốc'],
    ['Đầu nhân vật trên sàn', '5.55 unit', 'Mặt sàn Y = 4.0'],
    ['Bệ sụp — thời gian trụ', '0.4 s', 'Sau đó sập vĩnh viễn'],
    ['Hồi sinh', '0.18 s', 'GameManager.respawnDelay'],
], [5.2, 2.6, 9.0])
P()
H2('8.1  Kiểm chứng từng khoảng nhảy')
T(['Chặng', 'Khoảng cách', 'So với tầm nhảy đơn 7.22', 'Kết luận'], [
    ['A — hố X 14→16', '2.00', 'Biên +5.22', 'Rất dễ, đúng vai trò tutorial'],
    ['B — hố 42→48', '6.00', 'Biên +1.22', 'Vừa, phải nhảy từ mép'],
    ['B — hố 52→58', '6.00', 'Biên +1.22', 'Vừa'],
    ['C — 5 bệ sụp', '2.50 – 3.70', 'Biên +3.52 đến +4.72', 'Dễ về khoảng cách, khó về thời gian'],
    ['D — gai 3 đinh', '3.00', 'Biên +4.22', 'Dễ'],
    ['E — 12 bệ sụp', '3.70 đều', 'Biên +3.52', 'Khó vì 12 lần liên tiếp trong 0.4 s'],
    ['F — hố 176→182', '6.00', 'Biên +1.22', 'Vừa, có ArrowBooster cứu hộ'],
    ['F — gờ sang Dứa 3', '2.90 ngang, 2.60 dọc', 'Trong tầm', 'Biên hẹp, cần Đu Dây'],
], [4.4, 3.6, 3.8, 5.2], font=7.4)
P()
H2('8.2  Thời lượng dự kiến')
T(['Chặng', 'Dài', 'Chạy liền', 'Thực tế (có chết lại)'], [
    ['A', '36 unit', '4.5 s', '10 – 15 s'],
    ['B', '28 unit', '3.5 s', '12 – 20 s'],
    ['C', '36 unit', '4.5 s', '25 – 40 s'],
    ['D', '30 unit', '3.8 s', '20 – 35 s'],
    ['E', '46 unit', '5.8 s', '30 – 45 s'],
    ['F', '24 unit', '3.0 s', '15 – 25 s'],
    ['TỔNG', '200 unit', '25 s', '105 – 120 s'],
], [2.2, 2.6, 2.8, 5.4])


# =====================================================================
# §9
# =====================================================================
H1('HUD, Camera và Âm thanh', '§9')
H2('9.1  HUD — cái gì hiện ở đâu')
T(['Vị trí', 'Nội dung', 'Nguồn dữ liệu', 'Asset'], [
    ['Góc trái trên', 'Icon quả Dứa 72 × 72', 'Prefabs/Fruit_Pineapple sprite', 'Pineapple.png'],
    ['Cạnh icon', '[x/3] cỡ 48pt', 'GameManager.CollectedRelicsCount / TotalRelicsRequired', 'Font VT323'],
    ['Góc phải trên', 'LEVEL 05', 'GameManager.LevelIndex', 'Font VT323'],
    ['Dưới LEVEL', 'TIME mm:ss', 'GameManager.ElapsedTime', 'Font VT323'],
    ['Dưới TIME', '[1P] hoặc [2P]', 'GameSession.IsTwoPlayerMode', 'Font VT323'],
    ['Dưới mode', 'DEATHS 00', 'GameManager.DeathCount', 'Font VT323'],
    ['Dưới DEATHS', 'Nút Restart 56 × 56', 'Gọi GameManager.ResetLevel()', 'Restart.png'],
    ['Cạnh Restart', 'Nút Pause 56 × 56', 'Gọi PauseMenu.TogglePause()', 'pause.png'],
    ['Trên Cổng Thần', '[LOCKED x/3] đỏ → [OPEN 3/3] xanh', 'ExitGate.UpdateProgress()', 'TMP_Text StatusText'],
], [3.0, 4.2, 5.2, 3.4], font=7.4)
P()
NOTE('HUD trong màn này dùng uGUI Text (UnityEngine.UI.Text) với font VT323, KHÔNG dùng '
     'TextMeshPro — trừ duy nhất nhãn [LOCKED/OPEN] trên Cổng Thần vốn đã là TMP_Text trong '
     'prefab ExitGate. Lý do: TMP cần Essential Resources, uGUI thì không.', 'GHI CHÚ KỸ THUẬT')

H2('9.2  Camera')
T(['Thông số', 'Giá trị', 'Ghi chú'], [
    ['Kiểu', 'Orthographic', 'Game 2D, không dùng perspective'],
    ['orthographicSize', '5.5', 'Khung cao 11 unit, rộng ~19.5 unit ở 16:9'],
    ['smoothSpeed', '6.0', 'Lerp mỗi LateUpdate'],
    ['offset', '(0, 1.5, −10)', 'Nhìn cao hơn chân nhân vật 1.5 unit'],
    ['minY / maxY', '−2.0 / 16.0', 'Chặn camera không trôi khỏi màn'],
    ['Mục tiêu', 'P1, hoặc trung điểm P1–P2 khi 2P', 'SetTargets() gọi từ GameManager'],
], [3.4, 3.4, 8.8])
P('Camera tự tìm PlayerController nếu target1 còn trống — có coroutine dò lại mỗi 0.25 giây. '
  'Nhờ vậy mở Scene trực tiếp trong Editor rồi bấm Play vẫn thấy cảnh, không bị đứng im.', 9.8, first=0.5)

H2('9.3  Âm thanh theo sự kiện')
T(['Sự kiện', 'Clip', 'Ghi chú'], [
    ['Vào màn', 'bgm_level5_chaos_nexus.ogg', 'Phát một lần ở GameManager.Start()'],
    ['Bước chân', 'footstep_concrete_000..004', 'Màn 5 dùng concrete, random 5 biến thể'],
    ['Nhặt Dứa', 'powerUp2', 'PlaySfx(RelicSfx)'],
    ['Nhặt quả thưởng', 'threeTone2', 'PlaySfx(BonusFruitSfx)'],
    ['Mở Cổng Thần', 'impactBell_heavy_000', 'PlaySfx(GateUnlockSfx)'],
    ['Dây căng', 'zapThreeToneUp', 'Lặp mỗi 0.5 s khi dây ở mức đỏ'],
    ['Bấm nút UI', 'click_002', 'HUD và PauseMenu'],
    ['Hoàn thành màn', 'jingles_NES03', 'PlayJingle(VictoryJingle)'],
], [3.6, 5.0, 7.0], font=7.4)


# =====================================================================
# §10
# =====================================================================
H1('Hướng dẫn dựng trong Unity', '§10')
P('Toàn bộ màn đã được dựng sẵn bằng script Editor. Dev không cần kéo thả thủ công — chỉ cần '
  'chạy đúng menu. Nếu muốn dựng lại từ đầu thì làm theo thứ tự sau.', 9.8, first=0.5)
steps10 = [
    ('Bước 1', 'Mở Unity 6000.6.6f1, mở project D:\\TKGame\\OneHitDown, chờ import xong.'),
    ('Bước 2', 'Menu Tools → One Hit Down → Build CoreRig Prefab. Sinh Assets/Prefabs/CoreRig.prefab gồm Canvas + EventSystem + HUD + PauseMenu + IrisTransition + GameManager + AudioManager.'),
    ('Bước 3', 'Menu Tools → One Hit Down → Build Level 05 Scene (Chaos Nexus). Sinh Assets/Scenes/Level_05.unity với đủ 6 chặng và tự thêm vào Build Settings.'),
    ('Bước 4', 'Menu Tools → One Hit Down → Validate Level 05 Scene. Phải ra PASS: 3 Cổ Vật, 2 Quả Thưởng, 2 con lắc, rig Module 5 đầy đủ.'),
    ('Bước 5', 'Mở Assets/Scenes/Level_05.unity, bấm Play. Kiểm HUD hiện LEVEL 05 (không phải 01), TIME chạy, [0/3] đúng.'),
    ('Bước 6', 'Menu Tools → One Hit Down → Check TMP Readiness nếu nhãn trên Cổng Thần không hiện chữ.'),
]
for label, text in steps10:
    B(text, label + ': ')
P()
H2('10.1  Nếu phải dựng tay (dự phòng)')
P('Thứ tự bắt buộc, vì GameManager cần tham chiếu tới các object khác phải tồn tại trước:', 9.8, first=0.5)
order = [
    'Tạo Main Camera: tag MainCamera, orthographic, size 5.5, gắn CameraController.',
    'Tạo AudioManager: kéo prefab Assets/Prefabs/AudioManager.prefab vào Scene.',
    'Tạo LevelStart: kéo prefab, tách P1SpawnPoint.localPosition.x = −0.75 và P2SpawnPoint.localPosition.x = +0.75 (prefab gốc để cả hai ở 0,0,0 nên 2P sẽ chồng nhau).',
    'Tạo ExitGate: kéo prefab vào (194.0, 7.4).',
    'Tạo Canvas + EventSystem: Canvas ScreenSpaceOverlay sortingOrder 100, CanvasScaler 1920×1080 match 0.5; EventSystem gắn InputSystemUIInputModule (KHÔNG dùng StandaloneInputModule vì project đặt activeInputHandler = 1).',
    'Tạo HUD, PauseMenu, IrisTransition: gắn script, kéo tham chiếu theo bảng §9.1. PausePanel và IrisMask phải là object CON, không phải chính object mang script.',
    'Tạo GameManager: gắn script, kéo đủ 12 tham chiếu, set levelIndexOverride = 5.',
]
for i, text in enumerate(order, 1):
    B(text, f'{i}. ')
P()
NOTE('PausePanel phải là CON của object mang PauseMenu, vì PauseMenu.Awake() gọi '
     'pausePanel.SetActive(false). Nếu để chung object thì script tự tắt chính nó. Tương tự, '
     'IrisMask phải là CON của IrisTransition vì HideIris() tắt gameObject của Image.',
     'BẪY KHI GẮN SCRIPT')


# =====================================================================
# §11
# =====================================================================
H1('Checklist nghiệm thu', '§11')
P('Chạy hết 12 điểm dưới đây trước khi báo cáo hoàn thành. Mỗi điểm ghi rõ cách kiểm.', 9.8, first=0.5)
T(['#', 'Hạng mục', 'Cách kiểm', 'Đạt khi'], [
    ['1', 'Scene mở được', 'Mở Assets/Scenes/Level_05.unity', 'Không lỗi, Hierarchy có 7 nhóm'],
    ['2', 'Build Settings', 'File → Build Settings', 'Có Assets/Scenes/Level_05.unity, đã tick'],
    ['3', 'Camera bám nhân vật', 'Bấm Play, chạy sang phải', 'Camera đi theo, không đứng im'],
    ['4', 'HUD đúng số màn', 'Bấm Play, nhìn góc phải', 'Hiện LEVEL 05, không phải LEVEL 01'],
    ['5', 'Bộ đếm Cổ Vật', 'Nhặt quả Dứa đầu tiên ở X = 21', 'HUD đổi từ [0/3] sang [1/3]'],
    ['6', 'Hồi sinh tức thì', 'Rơi xuống hố ở X = 15', 'Sống lại sau ~0.18 s, DEATHS tăng 1'],
    ['7', 'Bệ sụp vĩnh viễn', 'Đứng lên bệ chặng C 0.5 s', 'Bệ rung rồi rơi, không hồi lại'],
    ['8', 'Đu dây 2P', 'Bật menu Tools → Dev → Toggle 2-Player Mode', 'Menu hiện dấu tick, chơi lại có 2 nhân vật + dây'],
    ['9', 'PauseMenu', 'Bấm Esc hoặc P', 'Panel TẠM DỪNG hiện, game dừng, 3 nút bấm được'],
    ['10', 'IrisTransition', 'Nhặt đủ 3 Dứa rồi vào Cổng', 'Màn hình khép tròn 0.35 s rồi mở lại'],
    ['11', 'Cổng Thần khoá đúng', 'Vào Cổng khi còn 0–2 Dứa', 'Cổng xám, nhãn [LOCKED x/3] màu đỏ'],
    ['12', 'Âm thanh', 'Nghe khi vào màn và nhặt quả', 'Có nhạc nền chaos_nexus, có tiếng powerUp2'],
], [0.7, 3.4, 5.2, 6.3], font=7.2)
P()
NOTE('Điểm 4 là lỗi đã từng xảy ra: GameSession.CurrentLevelIndex mặc định về 1 vì không có '
     'MainMenu gán giá trị. Đã sửa bằng field levelIndexOverride = 5 trong GameManager. Nếu '
     'sau này dựng MainMenu và LevelSelectMenu thì set levelIndexOverride = 0 để quay lại đọc '
     'từ GameSession.', 'LỊCH SỬ LỖI')


# =====================================================================
# §12
# =====================================================================
H1('Phụ lục A — Bảng toạ độ đầy đủ', '§12')
P('Bảng gom toàn bộ vật thể của màn, sắp theo trục X tăng dần. Cột “Prefab” ghi tên file trong '
  'Assets/Prefabs/ (hoặc Assets/Prefabs/Traps/). Cột “Set” ghi thông số cần chỉnh sau khi đặt.', 9.8, first=0.5)
rows12 = [
    ['1', 'L5_LevelStart', 'LevelStart', '3.0', '4.1', 'P1/P2 spawn ±0.75'],
    ['2', 'L5_A_StartLedge', 'StoneBlock', '7.0', '2.0', 'rộng 14'],
    ['3', 'L5_A_Pit', 'KillZone', '15.0', '1.5', 'rộng 2'],
    ['4', 'L5_Pendulum_01', 'SpikedBall', '21.0', '15.0', 'arm 9.5 · 55° · 1.2'],
    ['5', 'L5_Relic_1', 'Fruit_Pineapple', '21.0', '6.2', 'relic true'],
    ['6', 'L5_A_LedgeB', 'StoneBlock', '26.0', '2.0', 'rộng 20'],
    ['7', 'L5_A_SpikeRow', 'Spikes ×3', '30.0', '4.5', '3 đinh'],
    ['8', 'L5_B_EntryLedge', 'StoneBlock', '39.0', '2.0', 'rộng 6'],
    ['9', 'L5_Pendulum_02', 'SpikedBall', '45.0', '15.0', 'arm 8.0 · 55° · 2.4'],
    ['10', 'L5_B_PitLeft', 'KillZone', '45.0', '1.5', 'rộng 6'],
    ['11', 'L5_B_Island', 'StoneBlock', '50.0', '2.0', 'rộng 4'],
    ['12', 'L5_B_Bonus_Melon', 'Fruit_Melon', '50.0', '6.5', 'relic FALSE'],
    ['13', 'L5_Pendulum_03', 'SpikedBall', '55.0', '15.0', 'arm 8.0 · phase 1.5708'],
    ['14', 'L5_B_PitRight', 'KillZone', '55.0', '1.5', 'rộng 6'],
    ['15', 'L5_B_ExitLedge', 'StoneBlock', '61.0', '2.0', 'rộng 6'],
    ['16', 'L5_C_EntryLedge', 'StoneBlock', '67.0', '2.0', 'rộng 6'],
    ['17', 'L5_C_Trampoline', 'Traps/Trampoline', '68.0', '4.25', 'force 20'],
    ['18', 'L5_C_P1', 'Traps/FallingPlatform', '72.5', '4.75', 'permanent true'],
    ['19', 'L5_C_P2', 'Traps/FallingPlatform', '76.1', '4.75', 'permanent true'],
    ['20', 'L5_Relic_2', 'Fruit_Pineapple', '76.1', '6.8', 'relic true'],
    ['21', 'L5_C_P3', 'Traps/FallingPlatform', '79.7', '4.75', 'permanent true'],
    ['22', 'L5_C_Pit', 'KillZone', '80.0', '1.5', 'rộng 20'],
    ['23', 'L5_C_P4', 'Traps/FallingPlatform', '83.3', '4.75', 'permanent true'],
    ['24', 'L5_C_P5', 'Traps/FallingPlatform', '87.0', '4.75', 'permanent true'],
    ['25', 'L5_C_Saw', 'Saw', '89.0', '7.5', 'speed 720'],
    ['26', 'L5_C_Landing', 'StoneBlock', '95.0', '2.0', 'rộng 10'],
    ['27', 'L5_C_MovingPlatform', 'MovingPlatform', '96.0', '4.0', 'offset (0, 2.5)'],
    ['28', 'L5_C_FireTrap', 'FireTrap', '98.5', '4.55', 'cooldown 2'],
    ['29', 'L5_D_Spikes_1', 'Spikes ×3', '103.0', '4.5', '3 đinh'],
    ['30', 'L5_D_Saw_1', 'Saw', '108.0', '5.6', 'trên lối đi'],
    ['31', 'L5_D_RockHead', 'RockHead', '110.0', '13.0', 'distance 6'],
    ['32', 'L5_D_Saw_2', 'Saw', '114.0', '7.2', 'trần thấp'],
    ['33', 'L5_D_LowCeiling', 'SteelBeamHoriz', '114.0', '9.0', 'rộng 16 · cao 2'],
    ['34', 'L5_D_Floor', 'StoneBlock', '115.0', '2.0', 'rộng 30'],
    ['35', 'L5_D_Bonus_Strawberry', 'Fruit_Strawberry', '117.0', '6.0', 'relic FALSE'],
    ['36', 'L5_D_SpikeHead', 'SpikeHead', '120.0', '4.8', 'dir (−1,0) · dist 4'],
    ['37', 'L5_D_Saw_3', 'Saw', '124.0', '5.2', 'cao 1.2'],
    ['38', 'L5_D_Spikes_2', 'Spikes ×3', '127.0', '4.5', '3 đinh'],
    ['39', 'L5_E_Edge', 'StoneBlock', '132.0', '2.0', 'rộng 4'],
    ['40', 'L5_E_Pit', 'KillZone', '153.0', '1.5', 'rộng 48'],
    ['41', 'L5_E_Spikes', 'Spikes ×5', '158.0', '4.5', 'trên bệ G08'],
    ['42', 'L5_E_Arrow_1', 'Traps/ArrowBooster', '150.0', '5.8', 'dir (1,0.4)'],
    ['43', 'L5_E_Arrow_2', 'Traps/ArrowBooster', '155.0', '6.4', 'dir (1,0.4)'],
    ['44', 'L5_E_Arrow_3', 'Traps/ArrowBooster', '160.0', '7.0', 'dir (1,0.4)'],
    ['45', 'L5_E_OneWay', 'OneWayGold', '174.0', '5.4', 'rộng 4 · one-way'],
    ['46', 'L5_F_Arrow', 'Traps/ArrowBooster', '177.5', '6.4', 'dir (1,0.7)'],
    ['47', 'L5_Relic_3', 'Fruit_Pineapple', '179.5', '8.6', 'relic true'],
    ['48', 'L5_F_Saw', 'Saw', '184.5', '10.2', 'dưới Di Vật 3'],
    ['49', 'L5_F_GateLedge', 'StoneBlock', '191.0', '4.0', 'rộng 18 · mặt Y 6'],
    ['50', 'L5_ExitGate', 'ExitGate', '194.0', '7.4', 'prefab đã gán sẵn'],
    ['51', 'L5_F_AltarCap', 'SteelBlock2x2', '199.0', '13.0', 'trang trí'],
]
T(['#', 'GameObject', 'Prefab', 'X', 'Y', 'Thông số'], rows12,
  [0.7, 3.7, 3.9, 1.0, 1.0, 4.6], font=6.6)
P('Mười hai bệ sụp chặng E nằm ở X = 135.0 + 3.7 × i với i = 0..11, tức 135.0 · 138.7 · 142.4 · '
  '146.1 · 149.8 · 153.5 · 157.2 · 160.9 · 164.6 · 168.3 · 172.0 · 175.7, tất cả ở Y = 4.0.',
  9.4, first=0.5, before=3)
P('Hết tài liệu.', 9.0, italic=True, color=GREY, before=8)
