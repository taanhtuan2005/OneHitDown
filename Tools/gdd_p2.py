# -*- coding: utf-8 -*-
"""GDD Man 5 — phan 2: §4 chi tiet tung chang."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import gdd_base as G
from gdd_base import (doc, P, H1, H2, B, T, CODE, NOTE, PB,
                      INK, PINK, DEEP, GREY, WHITE)
from docx.shared import Pt, Cm

# =====================================================================
# §4
# =====================================================================
H1('Chi tiết từng chặng', '§4')
P('Mỗi chặng trình bày theo cùng một khuôn: mục đích, danh sách vật thể cần đặt (kèm toạ độ '
  'chính xác), rồi cách chơi đúng. Toạ độ trong bảng là Transform.position trong Unity, đơn '
  'vị unit, trục Z luôn bằng 0. Cột X ghi vị trí tâm; cột Y ghi vị trí tâm.', 9.8, first=0.5)

# ---------------- A ----------------
H2('4.1  Chặng A — Cổng Vào Đền  (X 0 → 36)')
P('Chặng duy nhất không có gì giết được người chơi ngoài một con lắc chậm, nhìn thấy từ xa. '
  'Nhiệm vụ không phải thử thách mà là dạy cách đọc nhịp con lắc.', 9.8, first=0.5)
T(['#', 'Tên GameObject', 'Prefab / Component', 'X', 'Y', 'Thông số cần set'], [
    ['1', 'L5_A_StartLedge', 'StoneBlock 9-slice', '7.0', '2.0', 'Rộng 14 · cao 4 · mặt trên Y = 4'],
    ['2', 'L5_LevelStart', 'LevelStart.prefab', '3.0', '4.1', 'P1SpawnPoint (−0.75, 0) · P2SpawnPoint (+0.75, 0)'],
    ['3', 'L5_A_LedgeB', 'StoneBlock 9-slice', '26.0', '2.0', 'Rộng 20 · cao 4 · mặt trên Y = 4'],
    ['4', 'L5_A_Pit', 'KillZone', '15.0', '1.5', 'Rộng 2 · cao 5 · isTrigger · Tag Hazard'],
    ['5', 'L5_Pendulum_01', 'SpikedBall.prefab', '21.0', '15.0', 'armLength 9.5 · maxAngle 55 · swingSpeed 1.2 · phaseOffset 0'],
    ['6', 'L5_A_SpikeRow', 'Spikes.prefab × 3', '30.0', '4.5', '3 đinh, cách nhau 1 unit'],
    ['7', 'L5_Relic_1', 'Fruit_Pineapple.prefab', '21.0', '6.2', 'fruitType Pineapple · countsAsRelic true · score 100'],
], [0.8, 3.4, 3.6, 1.1, 1.1, 6.2], font=7.4)
P('Cách chơi đúng: đứng ở mép trái hố (X = 14) ngoài tầm quét của quả cầu, chờ nó đi sang '
  'phải rồi chạy theo sau. Con lắc quét từ X = 13.22 đến X = 28.78, đáy cầu chạm Y = 4.70 — '
  'thấp hơn đầu nhân vật (Y = 5.55) nên đứng yên trong tầm quét là chết thật. Chu kỳ 5.24 '
  'giây, rất chậm, đủ để quan sát. Vùng nguy hiểm thực tế rộng 7.86 unit, chạy hết cần 0.98 '
  'giây, trong khi cửa sổ an toàn dài 1.85 giây — biên thoải mái 0.87 giây.', 9.8, first=0.5)
NOTE('Con lắc chặng A cố tình đặt thấp để dạy rằng “đứng trong tầm quét là chết”. Sang '
     'chặng B, hai con lắc được nâng lên chỉ sượt qua đầu — người chơi phải học lại một nhịp '
     'mới, và đó chính là cái bẫy.', 'DỤNG Ý THIẾT KẾ')

# ---------------- B ----------------
H2('4.2  Chặng B — Sảnh Con Lắc  (X 36 → 64)')
P('Hai con lắc ngược pha, treo cách nhau 10 unit, quét chồng lên nhau. Nhưng đây là cái bẫy '
  'nguy trang lớn nhất của màn: cả hai con lắc đều KHÔNG giết được người đứng trên sàn.', 9.8, first=0.5)
T(['#', 'Tên GameObject', 'Prefab / Component', 'X', 'Y', 'Thông số cần set'], [
    ['1', 'L5_B_EntryLedge', 'StoneBlock 9-slice', '39.0', '2.0', 'Rộng 6 · mặt Y = 4'],
    ['2', 'L5_B_Island', 'StoneBlock 9-slice', '50.0', '2.0', 'Rộng 4 · mặt Y = 4 · đảo nghỉ'],
    ['3', 'L5_B_ExitLedge', 'StoneBlock 9-slice', '61.0', '2.0', 'Rộng 6 · mặt Y = 4'],
    ['4', 'L5_B_PitLeft', 'KillZone', '45.0', '1.5', 'Rộng 6 · cao 5 · trigger'],
    ['5', 'L5_B_PitRight', 'KillZone', '55.0', '1.5', 'Rộng 6 · cao 5 · trigger'],
    ['6', 'L5_Pendulum_02', 'SpikedBall.prefab', '45.0', '15.0', 'armLength 8 · maxAngle 55 · swingSpeed 2.4 · phaseOffset 0'],
    ['7', 'L5_Pendulum_03', 'SpikedBall.prefab', '55.0', '15.0', 'armLength 8 · maxAngle 55 · swingSpeed 2.4 · phaseOffset 1.5708'],
    ['8', 'L5_B_Bonus_Melon', 'Fruit_Melon.prefab', '50.0', '6.5', 'countsAsRelic FALSE · score 100'],
], [0.8, 3.4, 3.6, 1.1, 1.1, 6.2], font=7.4)
P('Thông số then chốt: armLength 8 với trục treo ở Y = 15 nghĩa là đáy quả cầu thấp nhất là '
  'Y = 6.20. Đầu nhân vật đứng trên sàn là Y = 5.55. Quả cầu chỉ sượt qua phía trên đầu 0.65 '
  'unit — nhìn thì như sắp đập vào mặt, nhưng thực ra KHÔNG giết được người đứng yên.', 9.8, first=0.5)
P('Cái giết người chơi ở chặng B là hai hố rộng 6 unit hai bên đảo nghỉ. Tầm nhảy đơn xa '
  '7.22 unit — vừa đủ, với biên an toàn 1.22 unit. Phải nhảy từ đúng mép.', 9.8, first=0.5)
NOTE('Đây là chỗ dễ dựng sai nhất. Nhiều dev sẽ đặt armLength 9.5 như bản nháp cũ, khiến đáy '
     'cầu xuống Y = 4.70 — thấp hơn đầu nhân vật, và cả hành lang thành bất khả thi. Phải giữ '
     'armLength = 8 cho hai con lắc chặng B.', 'CẢNH BÁO KHI DỰNG')

# ---------------- C ----------------
H2('4.3  Chặng C — Cầu Bệ Sụp Vực  (X 64 → 100)')
P('Lần đầu người chơi gặp bệ sụp vĩnh viễn. Năm bệ bắc qua vực rộng 20 unit. Mỗi bệ sụp sau '
  '0.4 giây đứng lên và KHÔNG BAO GIỜ hồi lại trong lượt chơi — chỉ hồi khi bấm R.', 9.8, first=0.5)
T(['#', 'Tên GameObject', 'Prefab / Component', 'X', 'Y', 'Thông số cần set'], [
    ['1', 'L5_C_EntryLedge', 'StoneBlock 9-slice', '67.0', '2.0', 'Rộng 6 · mặt Y = 4'],
    ['2', 'L5_C_P1', 'Traps/FallingPlatform', '72.5', '4.75', 'isPermanentInRun true · shake 0.4 · fallSpeed 12'],
    ['3', 'L5_C_P2', 'Traps/FallingPlatform', '76.1', '4.75', 'như trên'],
    ['4', 'L5_C_P3', 'Traps/FallingPlatform', '79.7', '4.75', 'như trên'],
    ['5', 'L5_C_P4', 'Traps/FallingPlatform', '83.3', '4.75', 'như trên'],
    ['6', 'L5_C_P5', 'Traps/FallingPlatform', '87.0', '4.75', 'như trên'],
    ['7', 'L5_C_Landing', 'StoneBlock 9-slice', '95.0', '2.0', 'Rộng 10 · mặt Y = 4'],
    ['8', 'L5_C_Pit', 'KillZone', '80.0', '1.5', 'Rộng 20 · cao 5 · trigger'],
    ['9', 'L5_C_Saw', 'Saw.prefab', '89.0', '7.5', 'rotationSpeed 720'],
    ['10', 'L5_C_Trampoline', 'Traps/Trampoline', '68.0', '4.25', 'bounceForce 20 · bounceDirection (0,1)'],
    ['11', 'L5_C_MovingPlatform', 'MovingPlatform.prefab', '96.0', '4.0', 'moveOffset (0, 2.5) · moveSpeed 2'],
    ['12', 'L5_C_FireTrap', 'FireTrap.prefab', '98.5', '4.55', 'cooldownTime 2 · warningTime 0.35 · activeTime 1'],
    ['13', 'L5_Relic_2', 'Fruit_Pineapple.prefab', '76.1', '6.8', 'countsAsRelic true · score 100'],
], [0.8, 3.4, 3.6, 1.1, 1.1, 6.2], font=7.4)
P('Mặt trên của FallingPlatform là Y = 4.75 + 0.3125 = 5.06. Khoảng cách giữa hai bệ liên '
  'tiếp là 3.6 unit — ngắn hơn tầm nhảy đơn 7.22 unit rất nhiều, nên nhảy không khó. Cái khó '
  'là mỗi bệ chỉ trụ được 0.4 giây: phải nhảy liên tục, không được dừng lại suy nghĩ.', 9.8, first=0.5)
P('Cổ Vật 2 nằm ngay trên bệ P2, cao hơn mặt bệ 1.74 unit. Nghĩa là người chơi buộc phải '
  'đứng lâu hơn 0.4 giây ở một bệ đang rung — đây là bài học “tham thì chết”.', 9.8, first=0.5)
NOTE('FallingPlatform chỉ sập khi bị đạp TỪ TRÊN xuống (hàm IsHitFromAbove). Nhảy từ dưới '
     'lên xuyên qua bệ không làm nó sập. Đây là kẽ hở có chủ đích: người chơi giỏi có thể '
     'nhảy đôi vượt qua cả cụm bệ mà không cần đạp bệ nào.', 'MẸO CHO DEV')

# ---------------- D ----------------
H2('4.4  Chặng D — Hành Lang Gai & Cưa  (X 100 → 130)')
P('Không có bệ sụp, không có hố. Chỉ có bẫy tĩnh và trần thấp. Đây là bộ lọc kỹ năng thuần '
  'tuý: ai đã quen nhịp ở ba chặng trước thì qua, ai chưa thì chết liên tục cho tới khi quen.', 9.8, first=0.5)
T(['#', 'Tên GameObject', 'Prefab / Component', 'X', 'Y', 'Thông số cần set'], [
    ['1', 'L5_D_Floor', 'StoneBlock 9-slice', '115.0', '2.0', 'Rộng 30 · mặt Y = 4'],
    ['2', 'L5_D_LowCeiling', 'SteelBeamHoriz 9-slice', '114.0', '9.0', 'Rộng 16 · cao 2 · đáy trần Y = 8.0'],
    ['3', 'L5_D_Spikes_1', 'Spikes.prefab × 3', '103.0', '4.5', '3 đinh'],
    ['4', 'L5_D_Spikes_2', 'Spikes.prefab × 3', '127.0', '4.5', '3 đinh'],
    ['5', 'L5_D_Saw_1', 'Saw.prefab', '108.0', '5.6', 'lơ lửng ngay trên lối đi'],
    ['6', 'L5_D_Saw_2', 'Saw.prefab', '114.0', '7.2', 'lọt trong khoảng trần thấp'],
    ['7', 'L5_D_Saw_3', 'Saw.prefab', '124.0', '5.2', 'cao hơn mặt sàn 1.2'],
    ['8', 'L5_D_RockHead', 'RockHead.prefab', '110.0', '13.0', 'detectionDistance 6 · slamSpeed 18'],
    ['9', 'L5_D_SpikeHead', 'SpikeHead.prefab', '120.0', '4.8', 'dashDirection (−1, 0) · dashDistance 4 · dashSpeed 16'],
    ['10', 'L5_D_Bonus_Strawberry', 'Fruit_Strawberry.prefab', '117.0', '6.0', 'countsAsRelic FALSE · score 100'],
], [0.8, 3.4, 3.6, 1.1, 1.1, 6.2], font=7.4)
P('Trần thấp ở Y = 9.0 cao 2 unit nghĩa là đáy trần ở Y = 8.0. Nhân vật cao 1.55 unit, đứng '
  'trên sàn Y = 4 thì đầu ở Y = 5.55. Còn 2.45 unit khoảng trống — ít hơn tầm nhảy đơn 3.50, '
  'nên thậm chí NHẢY THƯỜNG cũng bị chặn. Đây là chỗ màn chơi tước đi công cụ mạnh nhất của '
  'người chơi mà không cần một dòng thông báo nào.', 9.8, first=0.5)
P('Con cưa thứ hai đặt ở Y = 7.2 nằm lọt trong khoảng trần thấp, quét đúng tầm đầu người chơi. '
  'Không thể nhảy qua — phải chờ nó xoay qua rồi đi bộ dưới lưỡi cưa.', 9.8, first=0.5)

# ---------------- E ----------------
H2('4.5  Chặng E — Chuỗi Sàn Sập Vĩnh Viễn  (X 130 → 176)')
P('Trái tim của màn chơi, là “Ác Mộng Quay Đầu” mà báo cáo nhắc tới. Mười hai bệ sụp liên '
  'tiếp bắc qua vực rộng 48 unit. Không có đảo nghỉ. Không có đường về. Bệ đầu tiên sụp là '
  'toàn bộ phía sau biến mất.', 9.8, first=0.5)
rows = [['1', 'L5_E_Edge', 'StoneBlock 9-slice', '132.0', '2.0', 'Rộng 4 · mặt Y = 4']]
for i in range(12):
    x = 135.0 + 3.7 * i
    note = 'Bệ khởi động' if i == 0 else ('Bệ cuối' if i == 11 else '')
    rows.append([str(i + 2), f'L5_E_G{i+1:02d}', 'Traps/FallingPlatform',
                 f'{x:.1f}', '4.0', note])
rows += [
    ['14', 'L5_E_OneWay', 'OneWayGold 9-slice', '174.0', '5.4', 'Rộng 4 · PlatformEffector2D useOneWay'],
    ['15', 'L5_E_Pit', 'KillZone', '153.0', '1.5', 'Rộng 48 · cao 5 · trigger'],
    ['16', 'L5_E_Arrow_1', 'Traps/ArrowBooster', '150.0', '5.8', 'boostDirection (1, 0.4) · boostForce 14'],
    ['17', 'L5_E_Arrow_2', 'Traps/ArrowBooster', '155.0', '6.4', 'boostDirection (1, 0.4) · boostForce 14'],
    ['18', 'L5_E_Arrow_3', 'Traps/ArrowBooster', '160.0', '7.0', 'boostDirection (1, 0.4) · boostForce 14'],
    ['19', 'L5_E_Spikes', 'Spikes.prefab × 5', '158.0', '4.5', '5 đinh đặt trên bệ G08'],
]
T(['#', 'Tên GameObject', 'Prefab', 'X', 'Y', 'Ghi chú'], rows,
  [0.8, 3.4, 3.9, 1.1, 1.1, 5.9], font=7.4)
P('Khoảng cách giữa hai bệ là 3.7 unit. Mặt bệ ở Y = 4.31. Phải nhảy liên tục mười hai lần, '
  'mỗi lần trong cửa sổ 0.4 giây. Tổng thời gian băng qua vực nếu không chết là khoảng 5.8 '
  'giây — nhưng thực tế người chơi sẽ chết vài lần trước khi qua được.', 9.8, first=0.5)
P('Ba bong bóng Mũi Tên Đẩy Khí đặt lơ lửng phía trên là lối thoát hiểm: nếu nhảy trượt, '
  'người chơi có thể chạm bong bóng để được đẩy lên và hồi Nhảy Đôi, cứu lại được một mạng. '
  'Đây là thiết kế “van xả” — màn chơi tàn nhẫn nhưng không tuyệt đối bất công.', 9.8, first=0.5)
NOTE('Nếu bỏ Cổ Vật 2 ở chặng C thì KHÔNG có đường quay lại. Người chơi phải bấm R để chơi '
     'lại từ đầu màn. Đây là cơ chế ức chế mạnh nhất của màn 5 — và là lý do HUD luôn hiện '
     '[x/3] ở góc trái màn hình.', 'CƠ CHẾ ỨC CHẾ')

# ---------------- F ----------------
H2('4.6  Chặng F — Cổng Thần & Đu Dây  (X 176 → 200)')
P('Chặng cuối diễn ra trên gờ đá cao Y = 6.0. Cổ Vật 3 lơ lửng ngoài tầm nhảy thường, phía '
  'trên một lưỡi cưa. Đây là chỗ duy nhất trong cả 5 màn mà kỹ thuật Đu Dây thực sự bắt buộc '
  '— chơi 1P vẫn qua được nhưng biên an toàn chỉ vài phần mười giây.', 9.8, first=0.5)
T(['#', 'Tên GameObject', 'Prefab / Component', 'X', 'Y', 'Thông số cần set'], [
    ['1', 'L5_F_GateLedge', 'StoneBlock 9-slice', '191.0', '4.0', 'Rộng 18 · mặt trên Y = 6.0'],
    ['2', 'L5_F_Pit', 'KillZone', '179.0', '1.5', 'Rộng 6 · cao 5 · trigger'],
    ['3', 'L5_F_Saw', 'Saw.prefab', '184.5', '10.2', 'quét ngay dưới Cổ Vật 3'],
    ['4', 'L5_F_Arrow', 'Traps/ArrowBooster', '177.5', '6.4', 'boostDirection (1, 0.7) · boostForce 14 · reactivateDelay 2.5'],
    ['5', 'L5_Relic_3', 'Fruit_Pineapple.prefab', '179.5', '8.6', 'countsAsRelic true · score 100'],
    ['6', 'L5_ExitGate', 'ExitGate.prefab', '194.0', '7.4', 'statusLabel và confettiVfx đã gán sẵn trong prefab'],
    ['7', 'L5_F_AltarCap', 'SteelBlock2x2', '199.0', '13.0', 'trang trí, KHÔNG collider'],
], [0.8, 3.4, 3.6, 1.1, 1.1, 6.2], font=7.4)
P('Cổ Vật 3 ở (179.5, 8.6). Từ mép gờ cổng (182, 6.0) nhảy sang trái, quỹ đạo nhảy đơn đạt '
  'tới X = 179.5 ở Y = 9.17 — cao hơn Cổ Vật 0.57 unit, vừa đủ chạm. Khi chạm, dây SoulTether '
  'căng ở mức 3.61 unit, nằm giữa ngưỡng vàng cam (3.00) và ngưỡng đỏ (3.75) — dây báo động '
  'nhưng chưa đứt.', 9.8, first=0.5)
P('Cách chơi Co-op chuẩn: P2 đứng ghì ở mép gờ cổng làm trụ. P1 nhảy sang trái, chạm Cổ Vật '
  '3, rồi dùng lực căng dây để văng ngược về. Toàn bộ cử chỉ mất khoảng 1.2 giây. Nếu hai '
  'người lệch nhau quá 0.1 giây, P1 rơi xuống cưa hoặc xuống hố.', 9.8, first=0.5)
P('Cách chơi 1P: nhảy đơn sang trái từ mép gờ, chạm Cổ Vật, rồi NGAY LẬP TỨC dùng Nhảy Đôi '
  'để quay về. Cửa sổ thành công rất hẹp vì sau khi chạm Cổ Vật, người chơi đang rơi với vận '
  'tốc ngang −8 unit/s.', 9.8, first=0.5)
NOTE('ArrowBooster ở (177.5, 6.4) hướng (1, 0.7) là đường cứu hộ: nếu nhảy hụt sang trái, '
     'người chơi rơi xuống sẽ chạm bong bóng và được bắn ngược lên gờ cổng. Đây là van xả '
     'thứ hai của màn.', 'VAN XẢ')

PB()
