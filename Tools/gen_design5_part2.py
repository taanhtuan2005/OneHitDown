# -*- coding: utf-8 -*-
"""Phan 2 cua generator: §4 -> §12. Duoc import tu gen_design5.py."""
import math


def build(ctx):
    doc = ctx['doc']
    para = ctx['para']
    h1 = ctx['h1']
    h2 = ctx['h2']
    bullet = ctx['bullet']
    table = ctx['table']
    code_block = ctx['code_block']
    note = ctx['note']
    page_break = ctx['page_break']
    PINK = ctx['PINK']
    GREY = ctx['GREY']
    INK = ctx['INK']
    Cm = ctx['Cm']
    Pt = ctx['Pt']
    WD_ALIGN_PARAGRAPH = ctx['WD_ALIGN_PARAGRAPH']

    # =================================================================
    # §4 CHI TIET TUNG CHANG
    # =================================================================
    h1('Chi tiết từng chặng', '§4')
    para('Mỗi chặng được trình bày theo cùng một khuôn: mục đích sư phạm, danh sách vật thể '
         'cần đặt (kèm toạ độ chính xác), rồi cách chơi đúng. Toạ độ trong bảng là toạ độ '
         'Transform.position trong Unity, đơn vị unit, trục Z luôn bằng 0.', first=0.6)

    # ---------------- CHANG A ----------------
    h2('4.1  Chặng A — Cổng Vào Đền  (X 0 → 36)')
    para('Đây là chặng duy nhất không có gì có thể giết người chơi ngoài một con lắc duy '
         'nhất, chậm, nhìn thấy từ xa. Nhiệm vụ của chặng không phải là thử thách mà là '
         'dạy người chơi cách đọc nhịp con lắc.', first=0.6)
    table(
        ['#', 'Tên GameObject', 'Prefab / Component', 'X', 'Y', 'Thông số cần set'],
        [
            ['1', 'L5_A_StartLedge', 'StoneBlock 9-slice', '7.0', '2.0',
             'Rộng 14 · cao 4 · mặt trên Y = 4'],
            ['2', 'L5_LevelStart', 'LevelStart.prefab', '3.0', '4.1',
             'P1SpawnPoint (−0.75, 0) · P2SpawnPoint (+0.75, 0)'],
            ['3', 'L5_A_LedgeB', 'StoneBlock 9-slice', '23.0', '2.0', 'Rộng 14 · cao 4'],
            ['4', 'L5_A_Pit', 'KillZone + BoxCollider2D', '15.0', '1.5',
             'Rộng 2 · cao 5 · isTrigger · Tag Hazard'],
            ['5', 'L5_Pendulum_01', 'SpikedBall.prefab', '21.0', '15.0',
             'armLength 10 · maxAngle 32 · swingSpeed 1.2 · phaseOffset 0'],
            ['6', 'L5_A_SpikeRow', 'Spikes.prefab × 3', '27.0', '4.5',
             '3 đinh, cách nhau 1 unit'],
            ['7', 'L5_Relic_1', 'Fruit_Pineapple.prefab', '30.0', '6.0',
             'fruitType Pineapple · countsAsRelic true · score 100'],
        ],
        widths=[0.9, 3.6, 3.9, 1.3, 1.2, 5.6], font=8.0)
    para('Cách chơi đúng: đứng ở mép trái hố (X = 14), chờ quả cầu đi sang phải rồi nhảy. '
         'Con lắc quét từ X = 15.70 đến X = 26.30, đáy cầu chạm Y = 4.20 — thấp hơn đầu '
         'nhân vật (Y = 5.55) nên đứng yên trong tầm quét là chết thật. Chu kỳ 5.24 giây, '
         'rất chậm, đủ để quan sát.', first=0.6)
    note('Con lắc chặng A cố tình đặt thấp để dạy rằng “đứng trong tầm quét là chết”. '
         'Sang chặng B, hai con lắc được nâng lên chỉ sượt qua đầu — người chơi phải học '
         'lại một nhịp mới.', 'DỤNG Ý THIẾT KẾ')

    # ---------------- CHANG B ----------------
    h2('4.2  Chặng B — Sảnh Con Lắc  (X 36 → 64)')
    para('Hai con lắc ngược pha, treo cách nhau 10 unit, quét chồng lên nhau. Không có '
         'vùng nào trong hành lang là an toàn tuyệt đối — người chơi buộc phải chạy theo '
         'nhịp thay vì đứng chờ.', first=0.6)
    table(
        ['#', 'Tên GameObject', 'Prefab / Component', 'X', 'Y', 'Thông số cần set'],
        [
            ['1', 'L5_B_EntryLedge', 'StoneBlock 9-slice', '39.0', '2.0', 'Rộng 6 · mặt Y = 4'],
            ['2', 'L5_B_Island', 'StoneBlock 9-slice', '50.0', '2.0',
             'Rộng 4 · mặt Y = 4 · đảo nghỉ giữa hai hố'],
            ['3', 'L5_B_ExitLedge', 'StoneBlock 9-slice', '61.0', '2.0', 'Rộng 6 · mặt Y = 4'],
            ['4', 'L5_B_PitLeft', 'KillZone', '45.0', '1.5', 'Rộng 6 · cao 5 · trigger'],
            ['5', 'L5_B_PitRight', 'KillZone', '55.0', '1.5', 'Rộng 6 · cao 5 · trigger'],
            ['6', 'L5_Pendulum_02', 'SpikedBall.prefab', '45.0', '15.0',
             'armLength 8 · maxAngle 55 · swingSpeed 2.4 · phaseOffset 0'],
            ['7', 'L5_Pendulum_03', 'SpikedBall.prefab', '55.0', '15.0',
             'armLength 8 · maxAngle 55 · swingSpeed 2.4 · phaseOffset 1.5708 (π/2)'],
            ['8', 'L5_B_Bonus_Melon', 'Fruit_Melon.prefab', '50.0', '6.5',
             'countsAsRelic FALSE · score 100'],
        ],
        widths=[0.9, 3.6, 3.9, 1.3, 1.2, 5.6], font=8.0)
    para('Thông số then chốt: armLength 8 và trục treo ở Y = 15 nghĩa là đáy quả cầu thấp '
         'nhất là Y = 6.20. Đầu nhân vật đứng trên sàn là Y = 5.55. Quả cầu chỉ sượt qua '
         'phía trên đầu 0.65 unit — nhìn thì như sắp đập vào mặt, nhưng thực ra KHÔNG giết '
         'được người đứng yên. Người chơi sẽ chết vì hoảng loạn nhảy bừa, không phải vì quả '
         'cầu.', first=0.6)
    para('Cái giết người chơi ở chặng B là hai hố rộng 6 unit hai bên đảo nghỉ. Tầm nhảy '
         'đơn xa 7.22 unit — vừa đủ, với biên an toàn chỉ 1.22 unit. Phải nhảy từ đúng mép.',
         first=0.6)
    note('Đây là chỗ dễ hiểu sai nhất khi dựng màn: nhiều dev sẽ đặt armLength 9.5 và '
         'maxAngle 65 như bản nháp cũ, khiến đáy cầu xuống Y = 5.50 — thấp hơn đầu nhân '
         'vật, và cả hành lang thành bất khả thi. Phải giữ armLength = 8.', 'CẢNH BÁO')

    # ---------------- CHANG C ----------------
    h2('4.3  Chặng C — Cầu Bệ Sụp Vực  (X 64 → 100)')
    para('Đây là lần đầu người chơi gặp bệ sụp vĩnh viễn. Năm bệ bắc qua một vực rộng 26 '
         'unit. Mỗi bệ sụp sau 0.4 giây đứng lên và KHÔNG BAO GIỜ hồi lại trong lượt chơi '
         '— chỉ hồi khi bấm R (ResetLevel).', first=0.6)
    table(
        ['#', 'Tên GameObject', 'Prefab / Component', 'X', 'Y', 'Thông số cần set'],
        [
            ['1', 'L5_C_EntryLedge', 'StoneBlock 9-slice', '66.0', '2.0', 'Rộng 4 · mặt Y = 4'],
            ['2', 'L5_C_P1', 'Traps/FallingPlatform.prefab', '72.5', '4.75',
             'isPermanentInRun true · shake 0.4 · fallSpeed 12'],
            ['3', 'L5_C_P2', 'Traps/FallingPlatform.prefab', '76.1', '4.75', 'như trên'],
            ['4', 'L5_C_P3', 'Traps/FallingPlatform.prefab', '79.7', '4.75', 'như trên'],
            ['5', 'L5_C_P4', 'Traps/FallingPlatform.prefab', '83.3', '4.75', 'như trên'],
            ['6', 'L5_C_P5', 'Traps/FallingPlatform.prefab', '87.0', '4.75', 'như trên'],
            ['7', 'L5_C_Landing', 'StoneBlock 9-slice', '93.0', '2.0', 'Rộng 6 · mặt Y = 4'],
            ['8', 'L5_C_Pit', 'KillZone', '80.0', '1.5', 'Rộng 26 · cao 5 · trigger'],
            ['9', 'L5_C_Saw', 'Saw.prefab', '89.0', '7.5', 'rotationSpeed 720'],
            ['10', 'L5_C_Trampoline', 'Traps/Trampoline.prefab', '68.0', '4.25',
             'bounceForce 20 · bounceDirection (0,1)'],
            ['11', 'L5_C_MovingPlatform', 'MovingPlatform.prefab', '95.0', '4.0',
             'moveOffset (0, 2.5) · moveSpeed 2'],
            ['12', 'L5_C_FireTrap', 'FireTrap.prefab', '98.5', '4.55',
             'cooldownTime 2 · warningTime 0.35 · activeTime 1'],
            ['13', 'L5_Relic_2', 'Fruit_Pineapple.prefab', '76.1', '6.8',
             'countsAsRelic true · score 100'],
        ],
        widths=[0.9, 3.6, 3.9, 1.3, 1.2, 5.6], font=8.0)
    para('Mặt trên của FallingPlatform là Y = 4.75 + 0.3125 = 5.06. Khoảng cách giữa hai '
         'bệ liên tiếp là 3.6 unit — ngắn hơn tầm nhảy đơn 7.22 unit rất nhiều, nên việc '
         'nhảy không khó. Cái khó là mỗi bệ chỉ trụ được 0.4 giây: người chơi phải nhảy '
         'liên tục, không được dừng lại suy nghĩ.', first=0.6)
    para('Cổ Vật 2 nằm ngay trên bệ P2. Nghĩa là người chơi buộc phải đứng lâu hơn 0.4 '
         'giây ở một bệ đang rung — đây là bài học “tham thì chết”.', first=0.6)
    note('FallingPlatform có cơ chế chỉ sập khi bị đạp TỪ TRÊN xuống (hàm IsHitFromAbove). '
         'Nhảy từ dưới lên xuyên qua bệ không làm nó sập. Đây là kẽ hở có chủ đích: người '
         'chơi giỏi có thể nhảy đôi vượt qua cả cụm bệ mà không cần đạp bệ nào.', 'MẸO CHO DEV')

    # ---------------- CHANG D ----------------
    h2('4.4  Chặng D — Hành Lang Gai & Cưa  (X 100 → 130)')
    para('Chặng này không có bệ sụp, không có hố. Nó chỉ có bẫy tĩnh và trần thấp. Đây là '
         'bộ lọc kỹ năng thuần tuý: ai đã quen nhịp ở ba chặng trước thì qua, ai chưa thì '
         'chết liên tục cho tới khi quen.', first=0.6)
    table(
        ['#', 'Tên GameObject', 'Prefab / Component', 'X', 'Y', 'Thông số cần set'],
        [
            ['1', 'L5_D_Floor', 'StoneBlock 9-slice', '115.0', '2.0',
             'Rộng 30 · mặt Y = 4'],
            ['2', 'L5_D_LowCeiling', 'SteelBeamHoriz 9-slice', '114.0', '9.0',
             'Rộng 16 · cao 2 · tạo khoảng trống chỉ 3 unit'],
            ['3', 'L5_D_Spikes_1', 'Spikes.prefab × 3', '103.0', '4.5', '3 đinh'],
            ['4', 'L5_D_Spikes_2', 'Spikes.prefab × 3', '127.0', '4.5', '3 đinh'],
            ['5', 'L5_D_Saw_1', 'Saw.prefab', '108.0', '5.6', 'lơ lửng ngay trên lối đi'],
            ['6', 'L5_D_Saw_2', 'Saw.prefab', '114.0', '7.2', 'trong khoảng trần thấp'],
            ['7', 'L5_D_Saw_3', 'Saw.prefab', '124.0', '5.2', 'cao hơn mặt sàn 1.2'],
            ['8', 'L5_D_RockHead', 'RockHead.prefab', '110.0', '13.0',
             'detectionDistance 6 · slamSpeed 18'],
            ['9', 'L5_D_SpikeHead', 'SpikeHead.prefab', '120.0', '4.8',
             'dashDirection (−1, 0) · dashDistance 4 · dashSpeed 16'],
            ['10', 'L5_D_Bonus_Strawberry', 'Fruit_Strawberry.prefab', '117.0', '6.0',
             'countsAsRelic FALSE · score 100'],
        ],
        widths=[0.9, 3.6, 3.9, 1.3, 1.2, 5.6], font=8.0)
    para('Trần thấp ở Y = 9.0 với chiều cao 2 unit nghĩa là đáy trần ở Y = 8.0. Nhân vật '
         'cao 1.55 unit, đứng trên sàn Y = 4 thì đầu ở Y = 5.55. Còn 2.45 unit khoảng trống '
         '— đủ để nhảy thường nhưng không đủ Nhảy Đôi. Đây là chỗ màn chơi tước đi công cụ '
         'mạnh nhất của người chơi mà không cần một dòng thông báo nào.', first=0.6)
    para('Con cưa thứ hai đặt ở Y = 7.2 nằm lọt trong khoảng trần thấp, quét đúng tầm đầu '
         'người chơi khi nhảy. Không thể nhảy qua — phải chờ nó xoay qua rồi đi bộ dưới '
         'lưỡi cưa.', first=0.6)

    # ---------------- CHANG E ----------------
    h2('4.5  Chặng E — Chuỗi Sàn Sập Vĩnh Viễn  (X 130 → 176)')
    para('Đây là trái tim của màn chơi, là “Ác Mộng Quay Đầu” mà báo cáo nhắc tới. Mười '
         'hai bệ sụp liên tiếp bắc qua vực rộng 46 unit. Không có đảo nghỉ. Không có đường '
         'về. Bệ đầu tiên sụp là toàn bộ phía sau biến mất.', first=0.6)
    table(
        ['#', 'Tên GameObject', 'Prefab', 'X', 'Y', 'Ghi chú'],
        [
            ['1', 'L5_E_Edge', 'StoneBlock 9-slice', '132.0', '2.0', 'Rộng 4 · mặt Y = 4'],
            ['2', 'L5_E_G01', 'Traps/FallingPlatform', '131.0', '4.0', 'Bệ khởi động'],
            ['3', 'L5_E_G02', 'Traps/FallingPlatform', '134.7', '4.0', ''],
            ['4', 'L5_E_G03', 'Traps/FallingPlatform', '138.4', '4.0', ''],
            ['5', 'L5_E_G04', 'Traps/FallingPlatform', '142.1', '4.0', ''],
            ['6', 'L5_E_G05', 'Traps/FallingPlatform', '145.8', '4.0', ''],
            ['7', 'L5_E_G06', 'Traps/FallingPlatform', '149.5', '4.0', ''],
            ['8', 'L5_E_G07', 'Traps/FallingPlatform', '153.2', '4.0', ''],
            ['9', 'L5_E_G08', 'Traps/FallingPlatform', '156.9', '4.0', ''],
            ['10', 'L5_E_G09', 'Traps/FallingPlatform', '160.6', '4.0', ''],
            ['11', 'L5_E_G10', 'Traps/FallingPlatform', '164.3', '4.0', ''],
            ['12', 'L5_E_G11', 'Traps/FallingPlatform', '168.0', '4.0', ''],
            ['13', 'L5_E_G12', 'Traps/FallingPlatform', '171.7', '4.0', 'Bệ cuối'],
            ['14', 'L5_E_OneWay', 'OneWayGold 9-slice', '174.0', '5.4',
             'Rộng 4 · PlatformEffector2D useOneWay'],
            ['15', 'L5_E_Pit', 'KillZone', '153.0', '1.5', 'Rộng 46 · cao 5 · trigger'],
            ['16', 'L5_E_Arrow_1', 'Traps/ArrowBooster', '150.0', '5.8',
             'boostDirection (1, 0.4) · boostForce 14'],
            ['17', 'L5_E_Arrow_2', 'Traps/ArrowBooster', '155.0', '6.4',
             'boostDirection (1, 0.4) · boostForce 14'],
            ['18', 'L5_E_Arrow_3', 'Traps/ArrowBooster', '160.0', '7.0',
             'boostDirection (1, 0.4) · boostForce 14'],
            ['19', 'L5_E_Spikes', 'Spikes.prefab × 5', '158.0', '4.5', '5 đinh trên bệ G08'],
        ],
        widths=[0.9, 3.4, 4.1, 1.3, 1.2, 5.6], font=8.0)
    para('Khoảng cách giữa hai bệ là 3.7 unit. Mặt bệ ở Y = 4.31. Người chơi phải nhảy liên '
         'tục mười hai lần, mỗi lần trong cửa sổ 0.4 giây. Tổng thời gian băng qua vực nếu '
         'không chết là khoảng 5.8 giây — nhưng thực tế người chơi sẽ chết vài lần trước khi '
         'qua được.', first=0.6)
    para('Ba bong bóng Mũi Tên Đẩy Khí đặt lơ lửng phía trên là lối thoát hiểm: nếu nhảy '
         'trượt, người chơi có thể chạm bong bóng để được đẩy lên và hồi Nhảy Đôi, cứu lại '
         'được một mạng. Đây là thiết kế “van xả” — màn chơi tàn nhẫn nhưng không tuyệt '
         'đối bất công.', first=0.6)
    note('Nếu bỏ Cổ Vật 2 ở chặng C thì KHÔNG có đường quay lại. Người chơi phải bấm R để '
         'chơi lại từ đầu màn. Đây là cơ chế “ức chế có chủ đích” mạnh nhất của màn 5 — '
         'và là lý do HUD luôn hiện [x/3] ở góc trái màn hình.', 'CƠ CHẾ ỨC CHẾ')

    # ---------------- CHANG F ----------------
    h2('4.6  Chặng F — Cổng Thần & Đu Dây  (X 176 → 200)')
    para('Chặng cuối diễn ra trên gờ đá cao Y = 6.0. Cổ Vật 3 lơ lửng ngoài tầm nhảy thường, '
         'phía trên một lưỡi cưa. Đây là chỗ duy nhất trong cả 5 màn mà kỹ thuật Đu Dây thực '
         'sự bắt buộc — chơi 1P vẫn qua được nhưng biên an toàn chỉ 0.5 unit.', first=0.6)
    table(
        ['#', 'Tên GameObject', 'Prefab / Component', 'X', 'Y', 'Thông số cần set'],
        [
            ['1', 'L5_F_GateLedge', 'StoneBlock 9-slice', '186.0', '4.0',
             'Rộng 8 · mặt trên Y = 6.0'],
            ['2', 'L5_F_GatePit', 'KillZone', '177.0', '1.5', 'Rộng 6 · cao 5 · trigger'],
            ['3', 'L5_F_Saw', 'Saw.prefab', '184.5', '10.2', 'quét ngay dưới Cổ Vật 3'],
            ['4', 'L5_F_Arrow', 'Traps/ArrowBooster.prefab', '177.5', '6.4',
             'boostDirection (1, 0.7) · boostForce 14 · reactivateDelay 2.5'],
            ['5', 'L5_Relic_3', 'Fruit_Pineapple.prefab', '179.5', '8.6',
             'countsAsRelic true · score 100'],
            ['6', 'L5_ExitGate', 'ExitGate.prefab', '194.0', '9.4',
             'statusLabel đã gán · confettiVfx đã gán'],
            ['7', 'L5_F_AltarCap', 'SteelBlock2x2', '199.0', '13.0',
             'trang trí, KHÔNG collider'],
        ],
        widths=[0.9, 3.6, 3.9, 1.3, 1.2, 5.6], font=8.0)
    para('Cổ Vật 3 ở (179.5, 8.6). Từ mép gờ cổng (182, 6.0) nhảy sang trái, quỹ đạo nhảy '
         'đơn đạt tới X = 179.5 ở Y = 9.17 — cao hơn Cổ Vật 0.57 unit, vừa đủ chạm. Nếu '
         'chạm, dây SoulTether căng ở mức 3.61 unit, vượt ngưỡng đỏ 3.75? Không — 3.61 nằm '
         'giữa ngưỡng vàng cam (3.00) và ngưỡng đỏ (3.75), tức là dây căng báo động nhưng '
         'chưa đứt.', first=0.6)
    para('Cách chơi Co-op chuẩn: P2 đứng ghì ở mép gờ cổng làm trụ. P1 nhảy sang trái, '
         'chạm Cổ Vật 3, rồi dùng lực căng dây để văng ngược về. Toàn bộ cử chỉ mất khoảng '
         '1.2 giây. Nếu P1 và P2 lệch nhau quá 0.1 giây, P1 rơi xuống cưa hoặc xuống hố.',
         first=0.6)
    para('Cách chơi 1P: nhảy đơn sang trái từ mép gờ, chạm Cổ Vật, rồi NGAY LẬP TỨC dùng '
         'Nhảy Đôi để quay về. Cửa sổ thành công rất hẹp vì sau khi chạm Cổ Vật, người chơi '
         'đang rơi với vận tốc ngang −8 unit/s. Phải bấm Nhảy Đôi trong khoảng 0.15 giây.',
         first=0.6)
    note('ArrowBooster ở (177.5, 6.4) hướng (1, 0.7) là đường cứu hộ: nếu nhảy hụt sang '
         'trái, người chơi rơi xuống sẽ chạm bong bóng và được bắn ngược lên gờ cổng. '
         'Đây là van xả thứ hai của màn.', 'VAN XẢ')

    page_break()
    return doc
