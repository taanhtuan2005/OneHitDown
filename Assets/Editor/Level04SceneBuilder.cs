// ====================================================================================================
// SCRIPT UNITY EDITOR: XÂY DỰNG SCENE MÀN 4 'Assets/Scenes/Level_04.unity' (SANCTUARY OF CRUSHING IDOLS)
// Người 4 — Phan Văn Tú (2351260693) — Module 4.
// Tuân thủ 100%: Docs/SCHEMA_CHI_TIET.md §3 Module 4 + §4 Bảng Prefab + §5 Quy tắc Scene.
//                 Docs/Phan_cong.md Mục III (Người 4) & CLAUDE.md.
//
// MỤC ĐÍCH:
//   1. Dựng trọn vẹn Màn 4 (Điện Thờ Thần Tượng / Tượng Đá Nghiền - Sanctuary of Crushing Idols) dài ~105 units:
//      - 3 Quả Cổ Vật Chính Orange (countsAsRelic = true) để mở Cổng Thần [3/3].
//      - 1 Quả Thưởng Phụ Cherries (countsAsRelic = false).
//      - Bẫy đặc trưng Màn 4: Tượng đá dập RockHead (cảm biến 0.25s), Khối đá gai SpikeHead (phóng ngang hẹp),
//        Cối xay quạt gió FanTrap thổi ngang ngược chiều (windDirection = (-1, 0), windForce = 15f),
//        Bệ nâng di động MovingPlatform, chông gai Spikes và hố sập DeathPit.
//   2. Gắn TRỌN BỘ HẠ TẦNG CỐT LÕI (CoreRig):
//      GameManager (levelIndexOverride = 4, totalRelicsRequired = 3) · CameraController · AudioManager ·
//      HUDController · PauseMenu · IrisTransition kèm Canvas + EventSystem.
//   3. Tự động thêm 'Assets/Scenes/Level_04.unity' vào EditorBuildSettings đúng vị trí giữa Level_03 và Level_05.
//
// Menu Editor: Tools -> One Hit Down -> Build Level 04 Scene (Sanctuary of Crushing Idols)
// Batch mode : -executeMethod OneHitDown.EditorTools.Level04SceneBuilder.BuildFromCommandLine
// ====================================================================================================

#if UNITY_EDITOR
using System;
using System.IO;
using OneHitDown.Core;
using OneHitDown.Items;
using OneHitDown.Level;
using OneHitDown.Player;
using OneHitDown.Traps;
using OneHitDown.UI;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace OneHitDown.EditorTools
{
    /// <summary>
    /// Script Editor tự động hóa việc dựng hoàn chỉnh Scene 'Assets/Scenes/Level_04.unity'
    /// theo thiết kế Điện Thờ Tượng Đá Nghiền (Sanctuary of Crushing Idols).
    /// </summary>
    public static class Level04SceneBuilder
    {
        private const string SceneDir = "Assets/Scenes";
        private const string ScenePath = "Assets/Scenes/Level_04.unity";
        private const string DevSceneDir = "Assets/Scenes/Dev";
        private const string DevScenePath = "Assets/Scenes/Dev/Dev_Nguoi4.unity";
        private const string LogTag = "<b>[Level04SceneBuilder]</b>";

        // Asset Paths
        private const string BgPurplePath = "Assets/Art/02_MoiTruong/PA1_Background/Purple.png";
        private const string TerrainPath = "Assets/Art/02_MoiTruong/PA1_Terrain/Terrain (16x16).png";

        // Khối đá xám 9-slice từ Terrain (16x16).png
        private const string StoneBlockSpriteName = "Terrain (16x16)_StoneBlock";
        private const string StoneInnerBricksName = "Terrain (16x16)_StoneInnerBricks";

        // Prefab Paths
        private const string CoreRigPrefabPath = "Assets/Prefabs/CoreRig.prefab";
        private const string AudioManagerPrefabPath = "Assets/Prefabs/AudioManager.prefab";
        private const string LevelStartPrefabPath = "Assets/Prefabs/LevelStart.prefab";
        private const string ExitGatePrefabPath = "Assets/Prefabs/ExitGate.prefab";

        private const string Player1PrefabPath = "Assets/Prefabs/Player1.prefab";
        private const string Player2PrefabPath = "Assets/Prefabs/Player2.prefab";
        private const string SoulTetherPrefabPath = "Assets/Prefabs/SoulTether.prefab";

        private const string OrangePrefabPath = "Assets/Prefabs/Fruit_Orange.prefab";
        private const string CherriesPrefabPath = "Assets/Prefabs/Fruit_Cherries.prefab";

        private const string RockHeadPrefabPath = "Assets/Prefabs/RockHead.prefab";
        private const string SpikeHeadPrefabPath = "Assets/Prefabs/SpikeHead.prefab";
        private const string MovingPlatformPrefabPath = "Assets/Prefabs/MovingPlatform.prefab";
        private const string FanTrapPrefabPath = "Assets/Prefabs/Traps/FanTrap.prefab";
        private const string SpikesPrefabPath = "Assets/Prefabs/Spikes.prefab";
        private const string DeathPitPrefabPath = "Assets/Prefabs/Traps/DeathPit.prefab";
        private const string FallingPlatformPrefabPath = "Assets/Prefabs/Traps/FallingPlatform.prefab";
        private const string SpikedBallPrefabPath = "Assets/Prefabs/SpikedBall.prefab";
        private const string TrampolinePrefabPath = "Assets/Prefabs/Traps/Trampoline.prefab";
        private const string SawPrefabPath = "Assets/Prefabs/Saw.prefab";
        private const string FireTrapPrefabPath = "Assets/Prefabs/FireTrap.prefab";
        private const string ArrowBoosterPrefabPath = "Assets/Prefabs/Traps/ArrowBooster.prefab";

        private const string PlatformChainPath = "Assets/Art/03_Bay/PA1_Traps/Platforms/Chain.png";
        private const string Box1Path = "Assets/Art/04_VatPham_dungOrkhong/PA1_Items/Boxes/Box1/Idle.png";
        private const string Box2Path = "Assets/Art/04_VatPham_dungOrkhong/PA1_Items/Boxes/Box2/Idle.png";

        private const float FloorBottomY = -6f;

        [MenuItem("Tools/One Hit Down/Build Level 04 Scene", false, 4)]
        public static void BuildScene()
        {
            BuildSceneInternal();
        }

        [MenuItem("Tools/One Hit Down/Build Dev_Nguoi4 Scene", false, 20)]
        public static void BuildDevScene()
        {
            BuildDevSceneInternal();
        }

        /// <summary>Dựng Scene nháp Dev_Nguoi4.unity để test riêng các bẫy, cơ quan và quả Module 4.</summary>
        public static bool BuildDevSceneInternal()
        {
            try
            {
                if (!Directory.Exists(DevSceneDir))
                {
                    Directory.CreateDirectory(DevSceneDir);
                }

                Scene scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);

                Sprite bgSprite = AssetDatabase.LoadAssetAtPath<Sprite>(BgPurplePath);
                Sprite stoneSprite = LoadSprite(TerrainPath, StoneBlockSpriteName);
                if (stoneSprite == null) stoneSprite = LoadSprite(TerrainPath, "Tile_16x16_X00_Y00");

                GameObject envGroup = new GameObject("--- 01. ENVIRONMENT ---");
                GameObject bgGo = new GameObject("Background_Purple");
                bgGo.transform.SetParent(envGroup.transform);
                bgGo.transform.position = new Vector3(25f, 5f, 5f);
                SpriteRenderer bgSr = bgGo.AddComponent<SpriteRenderer>();
                bgSr.sprite = bgSprite;
                bgSr.drawMode = SpriteDrawMode.Tiled;
                bgSr.size = new Vector2(70f, 25f);
                bgSr.sortingOrder = -100;

                GameObject camGo = new GameObject("Main Camera");
                camGo.tag = "MainCamera";
                camGo.transform.SetParent(envGroup.transform);
                camGo.transform.position = new Vector3(3.5f, 2.0f, -10f);
                Camera cam = camGo.AddComponent<Camera>();
                cam.orthographic = true;
                cam.orthographicSize = 5.5f;
                cam.backgroundColor = new Color(0.18f, 0.14f, 0.22f, 1f);
                camGo.AddComponent<AudioListener>();
                CameraController camCtrl = camGo.AddComponent<CameraController>();

                GameObject tg = new GameObject("--- 02. TERRAIN ---");
                BuildStoneBlock(tg.transform, "Floor", 0, 50, 0f, -4f, stoneSprite);
                BuildStoneBlock(tg.transform, "Wall_Left", -2, -1, 10f, -4f, stoneSprite);
                BuildStoneBlock(tg.transform, "Wall_Right", 51, 52, 10f, -4f, stoneSprite);
                BuildStoneBlock(tg.transform, "Ledge", 20, 26, 4f, 3f, stoneSprite);
                BuildStoneBlock(tg.transform, "Ceiling", 12, 16, 10f, 8f, stoneSprite);

                GameObject trg = new GameObject("--- 03. TRAPS ---");
                GameObject rockHeadPrefab = LoadPrefab(RockHeadPrefabPath);
                SpawnRockHead(rockHeadPrefab, trg.transform, "Dev_RockHead", new Vector3(14f, 6.5f, 0f));

                GameObject spikeHeadPrefab = LoadPrefab(SpikeHeadPrefabPath);
                SpawnSpikeHead(spikeHeadPrefab, trg.transform, "Dev_SpikeHead", new Vector3(35f, 1.5f, 0f), Vector2.left, 4f);

                GameObject fanPrefab = LoadPrefab(FanTrapPrefabPath);
                SpawnFanTrap(fanPrefab, trg.transform, "Dev_FanTrap", new Vector3(45f, 1.5f, 0f), Vector2.left, 15f);

                GameObject platPrefab = LoadPrefab(MovingPlatformPrefabPath);
                SpawnMovingPlatform(platPrefab, trg.transform, "Dev_MovingPlatform", new Vector3(22f, 1.5f, 0f), Vector2.zero, new Vector2(5f, 0f), 2.5f);

                GameObject ig = new GameObject("--- 04. ITEMS ---");
                LevelStartPoint startPoint = null;
                GameObject startPrefab = LoadPrefab(LevelStartPrefabPath);
                if (startPrefab != null)
                {
                    GameObject startGo = (GameObject)PrefabUtility.InstantiatePrefab(startPrefab);
                    startGo.transform.SetParent(ig.transform);
                    startGo.transform.position = new Vector3(2.5f, 0f, 0f);
                    startPoint = startGo.GetComponentInChildren<LevelStartPoint>(true);
                }

                ExitGate exitGate = null;
                GameObject exitPrefab = LoadPrefab(ExitGatePrefabPath);
                if (exitPrefab != null)
                {
                    GameObject exitGo = (GameObject)PrefabUtility.InstantiatePrefab(exitPrefab);
                    exitGo.transform.SetParent(ig.transform);
                    exitGo.transform.position = new Vector3(48f, 0f, 0f);
                    exitGate = exitGo.GetComponentInChildren<ExitGate>(true);
                }

                GameObject orangePrefab = LoadPrefab(OrangePrefabPath);
                SpawnFruit(orangePrefab, ig.transform, "Fruit_Orange_1", new Vector3(14f, 1f, 0f), true);
                SpawnFruit(orangePrefab, ig.transform, "Fruit_Orange_2", new Vector3(23f, 5f, 0f), true);
                SpawnFruit(orangePrefab, ig.transform, "Fruit_Orange_3", new Vector3(42f, 1f, 0f), true);

                GameObject coreGroup = new GameObject("--- 00. CORE ---");
                GameObject coreRigPrefab = LoadPrefab(CoreRigPrefabPath);
                if (coreRigPrefab != null)
                {
                    GameObject coreRigGo = (GameObject)PrefabUtility.InstantiatePrefab(coreRigPrefab);
                    coreRigGo.transform.SetParent(coreGroup.transform);
                    GameManager gm = coreRigGo.GetComponentInChildren<GameManager>(true);
                    if (gm != null)
                    {
                        SerializedObject gmSo = new SerializedObject(gm);
                        gmSo.FindProperty("startPoint").objectReferenceValue = startPoint;
                        gmSo.FindProperty("exitGate").objectReferenceValue = exitGate;
                        GameObject p1Prefab = LoadPrefab(Player1PrefabPath);
                        GameObject p2Prefab = LoadPrefab(Player2PrefabPath);
                        GameObject tetherPrefab = LoadPrefab(SoulTetherPrefabPath);
                        if (p1Prefab != null) gmSo.FindProperty("player1Prefab").objectReferenceValue = p1Prefab.GetComponent<PlayerController>();
                        if (p2Prefab != null) gmSo.FindProperty("player2Prefab").objectReferenceValue = p2Prefab.GetComponent<PlayerController>();
                        if (tetherPrefab != null) gmSo.FindProperty("soulTetherPrefab").objectReferenceValue = tetherPrefab.GetComponent<SoulTether>();
                        gmSo.FindProperty("levelIndexOverride").intValue = 4;
                        gmSo.FindProperty("totalRelicsRequired").intValue = 3;
                        gmSo.FindProperty("mainCamera").objectReferenceValue = camCtrl;
                        gmSo.ApplyModifiedProperties();
                    }
                }

                EditorSceneManager.MarkSceneDirty(scene);
                bool saved = EditorSceneManager.SaveScene(scene, DevScenePath);
                AssetDatabase.SaveAssets();
                AssetDatabase.Refresh();
                Debug.Log($"{LogTag} ĐÃ DỰNG THÀNH CÔNG SCENE NHÁP TẠI: {DevScenePath}");
                return saved;
            }
            catch (Exception ex)
            {
                Debug.LogError($"{LogTag} Lỗi dựng Dev_Nguoi4: {ex.Message}");
                return false;
            }
        }

        /// <summary>Dựng toàn bộ Scene; trả về true nếu lưu thành công.</summary>
        public static bool BuildSceneInternal()
        {
            try
            {
                if (EditorApplication.isPlaying)
                {
                    EditorUtility.DisplayDialog(
                        "Cảnh báo Play Mode",
                        "Unity hiện đang ở chế độ PLAY MODE (đang chạy game).\n\nVui lòng nhấn nút DỪNG PLAY (Stop) ở thanh công cụ trên cùng của Unity rồi bấm lại lệnh Build!",
                        "Đã hiểu");
                    return false;
                }

                if (File.Exists(ScenePath) && !Application.isBatchMode)
                {
                    if (!EditorUtility.DisplayDialog(
                        "Xác nhận ghi đè Level 04",
                        "Màn chơi 'Level_04.unity' đã tồn tại.\nBạn có chắc chắn muốn DỰNG LẠI và GHI ĐÈ toàn bộ không?",
                        "Ghi đè",
                        "Hủy bỏ (Bảo vệ Scene)"))
                    {
                        Debug.Log($"{LogTag} Đã hủy lệnh dựng lại để bảo vệ Level 04 hiện tại.");
                        return false;
                    }
                }

                EditorUtility.DisplayProgressBar("One Hit Down", "Đang dựng Scene Level_04 (Sanctuary of Crushing Idols)...", 0.1f);
                Debug.Log($"{LogTag} BẮT ĐẦU DỰNG SCENE LEVEL_04.UNITY...");

                if (!Directory.Exists(SceneDir))
                {
                    Directory.CreateDirectory(SceneDir);
                }

                // 1. Scene trống
                Scene scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);

                // 2. Sprite nền và địa hình đá điện thờ
                Sprite bgSprite = AssetDatabase.LoadAssetAtPath<Sprite>(BgPurplePath);
                Sprite stoneSprite = LoadSprite(TerrainPath, StoneBlockSpriteName);
                if (stoneSprite == null) stoneSprite = LoadSprite(TerrainPath, "Tile_16x16_X00_Y00");

                // 3. --- 01. ENVIRONMENT & BACKGROUND ---
                GameObject envGroup = new GameObject("--- 01. ENVIRONMENT & BACKGROUND ---");

                GameObject bgGo = new GameObject("Background_Purple");
                bgGo.transform.SetParent(envGroup.transform);
                bgGo.transform.position = new Vector3(110f, 6f, 5f);
                SpriteRenderer bgSr = bgGo.AddComponent<SpriteRenderer>();
                bgSr.sprite = bgSprite;
                bgSr.drawMode = SpriteDrawMode.Tiled;
                bgSr.size = new Vector2(265f, 35f);
                bgSr.sortingOrder = -100;

                GameObject camGo = new GameObject("Main Camera");
                camGo.tag = "MainCamera";
                camGo.transform.SetParent(envGroup.transform);
                camGo.transform.position = new Vector3(3.5f, 2.0f, -10f);
                Camera cam = camGo.AddComponent<Camera>();
                cam.orthographic = true;
                cam.orthographicSize = 5.5f;
                cam.backgroundColor = new Color(0.18f, 0.14f, 0.22f, 1f); // Tím u tịch thánh đường cổ
                camGo.AddComponent<AudioListener>();

                CameraController camCtrl = camGo.AddComponent<CameraController>();
                SerializedObject camSo = new SerializedObject(camCtrl);
                camSo.FindProperty("targetOrthoSize").floatValue = 5.5f;
                camSo.FindProperty("smoothSpeed").floatValue = 6f;
                camSo.FindProperty("offset").vector3Value = new Vector3(0f, 1.5f, -10f);
                camSo.FindProperty("minY").floatValue = -3f;
                camSo.FindProperty("maxY").floatValue = 16f;
                camSo.FindProperty("autoFindInterval").floatValue = 0.25f;
                camSo.ApplyModifiedProperties();

                EditorUtility.DisplayProgressBar("One Hit Down", "Dựng địa hình điện thờ đá mở rộng...", 0.3f);

                // 4. --- 02. TERRAIN & ARCHITECTURE ---
                GameObject terrainGroup = new GameObject("--- 02. TERRAIN & ARCHITECTURE ---");
                Transform tg = terrainGroup.transform;

                // Vách chắn hai đầu màn (chống rơi khỏi map mở rộng)
                BuildStoneBlock(tg, "Wall_Left", -2, -1, 14f, FloorBottomY, stoneSprite);
                BuildStoneBlock(tg, "Wall_Right", 233, 234, 14f, FloorBottomY, stoneSprite);

                // SÀN ĐIỆN THỜ:
                // [Chặng A]: Sàn xuất phát & khu 3 Tượng đá liên hoàn (x: 0..19, y: 0)
                BuildStoneBlock(tg, "Floor_A_Start", 0, 19, 0f, FloorBottomY, stoneSprite);

                // Trần treo 3 tượng đá Chặng A
                BuildStoneBlock(tg, "Ceiling_A_RockHead", 9, 18, 12f, 8.5f, stoneSprite);

                // [Chặng B]: Thử thách Bệ Sụt Lún (Falling Platform) & Hố Chông Tử Thần (x: 35..48)
                // - Bờ đón xuất phát an toàn (x: 35..37, y = 0)
                BuildStoneBlock(tg, "Floor_B_Entrance", 35, 37, 0f, FloorBottomY, stoneSprite);
                // - Đáy hố sâu chôn gai nhọn (x: 38..46, hạ sâu xuống y = -2.5f)
                BuildStoneBlock(tg, "Floor_B_PitBed", 38, 46, -2.5f, FloorBottomY, stoneSprite);
                // - Bờ đá mép vực lấy đà (x: 47..48, y = 0)
                BuildStoneBlock(tg, "Floor_B_Exit", 47, 48, 0f, FloorBottomY, stoneSprite);
                // - Trần đá Chặng B (x: 35..48, surfaceY = 12f, bottomY = 8.5f)
                BuildStoneBlock(tg, "Ceiling_B_SpikesArea", 35, 48, 12f, 8.5f, stoneSprite);

                // [Chặng C]: Sàn gờ cao khu vực Khe Hẹp Kép 2 Spike Head (x: 76..100, y: 5.0) - đón từ bệ số 3 xuống
                BuildStoneBlock(tg, "Floor_C_SpikeHeads", 76, 100, 5.0f, FloorBottomY, stoneSprite);

                // Vách trần Chặng C được nâng cao lên đáy y = 13.5f giúp nhân vật nhảy đôi qua thoải mái
                BuildStoneBlock(tg, "Ceiling_C_HighTunnel", 78, 98, 15.5f, 13.5f, stoneSprite);

                // [Chặng D]: Đại Điện Con Lắc Cầu Gai & Bạt Nhún Lò Xo (x: 101..128, y: 0)
                BuildStoneBlock(tg, "Floor_D_SawAndHammer", 101, 128, 0f, FloorBottomY, stoneSprite);

                // Vòm trần đá vĩ đại treo Con Lắc Cầu Gai (x: 114..127, y: 12f..10.0f)
                BuildStoneBlock(tg, "Ceiling_D_Arch", 114, 127, 12f, 10.0f, stoneSprite);

                // --- 3 CHẶNG BẪY MỚI MỞ RỘNG (CHẶNG E, F, G) ---
                // [Chặng E - Lò Lửa & Mũi Cực Tốc]: Sàn đá (x: 132..154, y: 0)
                BuildStoneBlock(tg, "Floor_E_FireAndTether", 132, 154, 0f, FloorBottomY, stoneSprite);

                // [Chặng F - Đu Dây Vực Sâu & Cánh Quạt Ngang]:
                // Cột mỏ neo 1 (x: 159..161, y: 2.0)
                BuildStoneBlock(tg, "Pillar_F_Anchor1", 159, 161, 2.0f, FloorBottomY, stoneSprite);
                // Cột mỏ neo 2 (x: 168..170, y: 4.5)
                BuildStoneBlock(tg, "Pillar_F_Anchor2", 168, 170, 4.5f, FloorBottomY, stoneSprite);

                // [Chặng G - Đại Điện Cổng Thần Cổ]: Kéo dài phần đất liền — PA2 mở rộng đến x=232 để chứa đủ 4 vùng
                BuildStoneBlock(tg, "Floor_G_ExitAltar", 176, 232, 0f, FloorBottomY, stoneSprite);
                // Vòm trần Đại Điện Phong Ấn — mở rộng phủ toàn Chặng G PA2 (x: 199..232, y: 12f..10.0f)
                // PA2: Ceiling kéo dài để SpikedBall có điểm treo hợp lệ trên toàn phòng
                BuildStoneBlock(tg, "Ceiling_G_TempleDome", 199, 232, 12f, 10.0f, stoneSprite);

                EditorUtility.DisplayProgressBar("One Hit Down", "Đặt bẫy Tượng Đá, Khối Gai và Quạt Gió...", 0.5f);

                // 5. --- 03. TRAPS & HAZARDS ---
                GameObject trapGroup = new GameObject("--- 03. TRAPS & HAZARDS ---");
                Transform trg = trapGroup.transform;

                GameObject rockHeadPrefab = LoadPrefab(RockHeadPrefabPath);
                GameObject spikeHeadPrefab = LoadPrefab(SpikeHeadPrefabPath);
                GameObject fanPrefab = LoadPrefab(FanTrapPrefabPath);
                GameObject platformPrefab = LoadPrefab(MovingPlatformPrefabPath);
                GameObject spikesPrefab = LoadPrefab(SpikesPrefabPath);
                GameObject deathPitPrefab = LoadPrefab(DeathPitPrefabPath);
                GameObject fallingPlatformPrefab = LoadPrefab(FallingPlatformPrefabPath);
                GameObject sawPrefab = LoadPrefab(SawPrefabPath);
                GameObject fireTrapPrefab = LoadPrefab(FireTrapPrefabPath);
                GameObject arrowBoosterPrefab = LoadPrefab(ArrowBoosterPrefabPath);

                // [CHẶNG A] 3 Tượng Đá Nghiền (RockHead) xếp cạnh nhau cách nhau 1/4 ô (0.25), rơi lần lượt cách nhau 1s lặp lại
                SpawnRockHead(rockHeadPrefab, trg, "RockHead_Wave_1", new Vector3(11.0f, 6.5f, 0f), 2.5f, 6.5f, 0.2f, 18f, 4.5f, true, 0.0f, 3.0f);
                SpawnRockHead(rockHeadPrefab, trg, "RockHead_Wave_2", new Vector3(13.65f, 6.5f, 0f), 2.5f, 6.5f, 0.2f, 18f, 4.5f, true, 1.0f, 3.0f);
                SpawnRockHead(rockHeadPrefab, trg, "RockHead_Wave_3", new Vector3(16.3f, 6.5f, 0f), 2.5f, 6.5f, 0.2f, 18f, 4.5f, true, 2.0f, 3.0f);

                // Miệng hố mở rộng tổng cộng đúng 15 ô đất sụt liên hoàn không ngắt quãng (x: 20..34):
                for (int i = 0; i < 15; i++)
                {
                    SpawnDeathPit(deathPitPrefab, trg, $"DeathPit_A_{i + 1}", new Vector3(20.5f + i * 1.0f, -0.6875f, 0f));
                }

                // [CHẶNG B] THỬ THÁCH SÀN ĐÁ SỤT LÚN (FALLING PLATFORMS) & HỐ CHÔNG TỬ THẦN (PHƯƠNG ÁN 3)
                // - Thảm chông nhọn cắm dưới đáy hố (đỉnh gai ở y = -2.0f, cách bệ 2m):
                SpawnSpikes(spikesPrefab, trg, "Spikes_B_Pit_1", new Vector3(38.5f, -2.0f, 0f));
                SpawnSpikes(spikesPrefab, trg, "Spikes_B_Pit_2", new Vector3(40.0f, -2.0f, 0f));
                SpawnSpikes(spikesPrefab, trg, "Spikes_B_Pit_3", new Vector3(41.5f, -2.0f, 0f));
                SpawnSpikes(spikesPrefab, trg, "Spikes_B_Pit_4", new Vector3(43.0f, -2.0f, 0f));
                SpawnSpikes(spikesPrefab, trg, "Spikes_B_Pit_5", new Vector3(44.5f, -2.0f, 0f));
                SpawnSpikes(spikesPrefab, trg, "Spikes_B_Pit_6", new Vector3(45.5f, -2.0f, 0f));

                // - Hai bệ đá sụt lún bắc ngang miệng hố tại cao độ y = -0.1f (ngang mặt đất lối vào):
                // Bệ 1: đón từ bờ đá x = 37, nằm ở x = 39.5 (rộng 2 ô)
                SpawnFallingPlatform(fallingPlatformPrefab, trg, "FallingPlatform_B_1", new Vector3(39.5f, -0.1f, 0f), 0.55f, false, 2.2f);
                // Bệ 2: cách Bệ 1 khoảng 2.5 ô để lấy đà nhảy sang bờ ra x = 47, nằm ở x = 44.0 (rộng 2 ô)
                SpawnFallingPlatform(fallingPlatformPrefab, trg, "FallingPlatform_B_2", new Vector3(44.0f, -0.1f, 0f), 0.55f, false, 2.2f);

                // [VỰC SÂU MỞ RỘNG x: 49..75 VỚI 3 BỆ DI CHUYỂN SO LE BẬC THANG ĐỀU NHAU]
                // Bệ 1 (Thấp / Bên trái): y = 1.2f, tuần tra ngang từ x = 52.0 tới 57.0 (biên độ 5.0)
                SpawnMovingPlatform(platformPrefab, trg, "MovingPlatform_1_Low", new Vector3(52.0f, 1.2f, 0f), Vector2.zero, new Vector2(5.0f, 0f), 2.8f);
                // Bệ 2 (Cao / Ở giữa): y = 3.8f (+2.6 so với bệ 1), tuần tra ngang từ x = 60.0 tới 65.0 (biên độ 5.0)
                SpawnMovingPlatform(platformPrefab, trg, "MovingPlatform_2_High", new Vector3(60.0f, 3.8f, 0f), Vector2.zero, new Vector2(5.0f, 0f), 2.6f);
                // Bệ 3 (Cao đỉnh / Bên phải): y = 6.4f (+2.6 so với bệ 2), tuần tra ngang từ x = 68.0 tới 73.5 (biên độ 5.5) - camera kéo theo giữ trọn khung hình
                SpawnMovingPlatform(platformPrefab, trg, "MovingPlatform_3_Top", new Vector3(68.0f, 6.4f, 0f), Vector2.zero, new Vector2(5.5f, 0f), 2.8f);

                // [CHẶNG C] Cụm Khe Hẹp Kép 2 Spike Head đập đối xứng nhau trên sàn y = 5.0
                // SpikeHead_Right được dịch sang phải ra ngoài ô tròn đỏ tại x = 97.0
                SpawnSpikeHead(spikeHeadPrefab, trg, "SpikeHead_Left", new Vector3(81.0f, 5.9f, 0f), Vector2.right, 2.5f, 15f, 5f, 1.3f, 0.72f);
                SpawnSpikeHead(spikeHeadPrefab, trg, "SpikeHead_Right", new Vector3(97.0f, 5.9f, 0f), Vector2.left, 2.5f, 15f, 5f, 1.3f, 0.72f);

                // Lưỡi cưa quay di động theo hàng ngang tuần tra giữa 2 khối Spike Head (tại ô chấm đỏ x = 86.0, y = 8.5)
                SpawnSaw(sawPrefab, trg, "Saw_Air_SpikeHeadMiddle", new Vector3(86.0f, 8.5f, 0f), PatrolAxis.Horizontal, 3.5f, 5.0f);

                // [CHẶNG D] CON LẮC CẦU GAI KHỔNG LỒ & ĐỆM NHÚN LÒ XO (PHƯƠNG ÁN 1)
                // - Lưỡi cưa quay [Saw] tuần tra đoạn sàn đầu (từ x = 105.0 đến 108.5):
                SpawnSaw(sawPrefab, trg, "Saw_Floor_ChặngD", new Vector3(105.0f, 0.85f, 0f), PatrolAxis.Horizontal, 3.0f, 3.5f);

                // - Đệm nhún lò xo [Trampoline] đặt tại x = 112.0f (bật tung người chơi lên cao):
                GameObject trampolinePrefab = LoadPrefab(TrampolinePrefabPath);
                SpawnTrampoline(trampolinePrefab, trg, "Trampoline_D", new Vector3(112.0f, 0.45f, 0f), 18.5f);

                // - Con Lắc Cầu Gai Khổng Lồ [SpikedBall] treo từ đỉnh vòm trần y = 10.0f:
                GameObject spikedBallPrefab = LoadPrefab(SpikedBallPrefabPath);
                SpawnSpikedBall(spikedBallPrefab, trg, "SpikedBall_Pendulum_D", new Vector3(120.5f, 10.0f, 0f), 8.0f, 50f, 1.8f, 0f);

                // ==================== 3 CHẶNG BẪY MỚI (E, F, G) ====================
                // [CHẶNG E] HÀNH LANG BẪY LỬA SÓNG SO LE + MŨI TÊN GIA TỐC (x: 132..154)
                // ─── Phương Án 1: ArrowBooster & Sóng Lửa So Le ───
                // Cluster A (sóng 1): x = 135.0, 137.0 — cooldown 2.8s, warning 0.4s, active 1.1s
                // Cluster B (sóng 2): x = 140.5, 142.5 — cooldown/active lệch pha nửa chu kỳ so với A
                // Cluster C (sóng 3): x = 146.5, 148.5 — pha cầu nối 1/4 chu kỳ
                // ArrowBooster tại x = 152.5 đẩy người chơi vào Chặng F qua khoảng vực
                // Cluster A — sóng lửa gốc (phase 0)
                SpawnFireTrap(fireTrapPrefab, trg, "FireTrap_E_A1", new Vector3(135.0f, 0.25f, 0f), 2.8f, 0.4f, 1.1f);
                SpawnFireTrap(fireTrapPrefab, trg, "FireTrap_E_A2", new Vector3(137.0f, 0.25f, 0f), 2.8f, 0.4f, 1.1f);
                // - Khoảng trống an toàn ở giữa: x = 138..139 (2 ô bằng phẳng, nơi đặt quả Cam 3 trên không ở x = 138.5, y = 2.0)
                // Cluster B — lệch pha: active + warning nhỏ hơn để không đồng loạt với Cluster A
                SpawnFireTrap(fireTrapPrefab, trg, "FireTrap_E_B1", new Vector3(140.5f, 0.25f, 0f), 1.4f, 0.35f, 1.3f);
                SpawnFireTrap(fireTrapPrefab, trg, "FireTrap_E_B2", new Vector3(142.5f, 0.25f, 0f), 1.4f, 0.35f, 1.3f);
                // Cluster C — sóng thứ 3 cuối hành lang (thay thế Saw cũ), pha cầu nối giữa A và B
                SpawnFireTrap(fireTrapPrefab, trg, "FireTrap_E_C1", new Vector3(146.5f, 0.25f, 0f), 2.1f, 0.4f, 1.0f);
                SpawnFireTrap(fireTrapPrefab, trg, "FireTrap_E_C2", new Vector3(148.5f, 0.25f, 0f), 2.1f, 0.4f, 1.0f);
                // MŨI TÊN GIA TỐC tại cuối sàn (x=132..154) — đẩy người chơi vượt vực vào MovingPlatform_F_Bridge
                SpawnArrowBooster(arrowBoosterPrefab, trg, "ArrowBooster_E_Launch",
                    new Vector3(152.5f, 0.5f, 0f),
                    new Vector2(1.0f, 0.45f),
                    16f, 2.5f);

                // Hai cột mỏ neo cao chênh vênh: Cột 1 ở (160.0, 2.0), Cột 2 ở (169.0, 4.5)
                // - Bệ di chuyển ngang đưa người chơi từ mép sàn x = 154 sang mép cột x = 159:
                // Quỹ đạo CHỈ TRONG PHẠM VI VẠCH KẺ VÀNG (từ x = 155.0 đến x = 158.0):
                // Bệ rộng 2.0 (tâm từ x = 156.0 đến x = 157.0), mép trái chạm x = 155, mép phải chạm x = 158, không chạm vách tường
                SpawnMovingPlatform(platformPrefab, trg, "MovingPlatform_F_Bridge", new Vector3(156.0f, 1.2f, 0f), Vector2.zero, new Vector2(1.0f, 0f), 2.0f);

                // - Cối xay Quạt Gió Thổi Ngang đẩy lùi sang trái ở Cột 1 cản bước nhảy
                SpawnFanTrap(fanPrefab, trg, "FanTrap_F_Left", new Vector3(165.0f, 3.0f, 0f), Vector2.left, 12.0f);
                // - 1 Khối SpikeHead bảo vệ khe hẹp giữa 2 cột mỏ neo
                SpawnSpikeHead(spikeHeadPrefab, trg, "SpikeHead_F_Guard", new Vector3(164.5f, 5.0f, 0f), Vector2.down, 2.5f, 14f, 4f, 1.2f, 0.75f);
                // - Bệ di chuyển thứ hai đưa từ Cột 2 vào Đại Điện Cổng Thần
                SpawnMovingPlatform(platformPrefab, trg, "MovingPlatform_F_Exit", new Vector3(172.0f, 3.5f, 0f), Vector2.zero, new Vector2(3.5f, -2.0f), 2.5f);

                // ═══════════════════════════════════════════════════════════════
                // [CHẶNG G] THÁNH ĐƯỜNG PHONG ẤN — PHƯƠNG ÁN 2: "TRÌNH TỰ PHONG ẤN"
                // Phòng cuối mở rộng x: 176..232 — 4 vùng leo thang cường độ, thuần chủ đề Búa Đá & Xích Gai
                // ═══════════════════════════════════════════════════════════════

                // ─────────────────────────────────────────────────────────────
                // VÙNG 1 — CỔNG BÚA ĐÁ (x=176..188)
                // 2 SpikeHead đập đối nhau với khoảng cách đủ rộng (10 ô giữa 2 đầu)
                // Vùng an toàn ở giữa: x=179..185 (6 ô) — kể cả khi cả 2 cùng tấn công vẫn không chạm nhau
                // 2 Spikes gai sàn thu hẹp vùng đứng, buộc phải nhảy + tính nhịp đập
                // ─────────────────────────────────────────────────────────────
                // SpikeHead trái (x=177) → tấn công phải đến x=179.0 → dừng cách vùng an toàn 0 ô
                SpawnSpikeHead(spikeHeadPrefab, trg, "SpikeHead_G_Gate_L",
                    new Vector3(177.0f, 1.9f, 0f), Vector2.right, 2.0f, 18f, 4f, 1.0f, 0.72f);
                // SpikeHead phải (x=187) → tấn công trái đến x=185.0 → dừng cách vùng an toàn 0 ô
                SpawnSpikeHead(spikeHeadPrefab, trg, "SpikeHead_G_Gate_R",
                    new Vector3(187.0f, 1.9f, 0f), Vector2.left, 2.0f, 18f, 4f, 1.2f, 0.72f);
                // Gai sàn x=180.5 & x=183.5 — thu hẹp vùng đứng an toàn trong khe, buộc phải nhảy
                SpawnSpikes(spikesPrefab, trg, "Spikes_G_Gate_1", new Vector3(180.5f, 0.0f, 0f));
                SpawnSpikes(spikesPrefab, trg, "Spikes_G_Gate_2", new Vector3(183.5f, 0.0f, 0f));

                // ─────────────────────────────────────────────────────────────
                // VÙNG 2 — 2 DÃY LỬA TỨ PHƯƠNG (x=188..202)
                // DÃY A (4 đuốc sát nhau): x=189,190,191,192 — 4 ô liên tiếp
                // KHOẢNG NÉ AN TOÀN: x=193,194,195 (3 ô) — người chơi đứng đây khi lửa bật
                // DÃY B (4 đuốc sát nhau): x=196,197,198,199 — 4 ô liên tiếp
                // Dãy A và Dãy B cùng timing → bật/tắt đồng thời → khi lửa bật đứng ở gap; khi tắt lao qua
                // ─────────────────────────────────────────────────────────────
                // Dãy A — 4 đuốc liền kề (xếp sát nhau, cùng bật)
                SpawnFireTrap(fireTrapPrefab, trg, "FireTrap_G_A1", new Vector3(189.0f, 0.25f, 0f), 2.5f, 0.4f, 1.2f);
                SpawnFireTrap(fireTrapPrefab, trg, "FireTrap_G_A2", new Vector3(190.0f, 0.25f, 0f), 2.5f, 0.4f, 1.2f);
                SpawnFireTrap(fireTrapPrefab, trg, "FireTrap_G_A3", new Vector3(191.0f, 0.25f, 0f), 2.5f, 0.4f, 1.2f);
                SpawnFireTrap(fireTrapPrefab, trg, "FireTrap_G_A4", new Vector3(192.0f, 0.25f, 0f), 2.5f, 0.4f, 1.2f);
                // --- GAP 3 ô (x=193,194,195) — VÙNG AN TOÀN KHI LỬA BẬT ---
                // Dãy B — 4 đuốc liền kề (xếp sát nhau, cùng bật với Dãy A)
                SpawnFireTrap(fireTrapPrefab, trg, "FireTrap_G_B1", new Vector3(196.0f, 0.25f, 0f), 2.5f, 0.4f, 1.2f);
                SpawnFireTrap(fireTrapPrefab, trg, "FireTrap_G_B2", new Vector3(197.0f, 0.25f, 0f), 2.5f, 0.4f, 1.2f);
                SpawnFireTrap(fireTrapPrefab, trg, "FireTrap_G_B3", new Vector3(198.0f, 0.25f, 0f), 2.5f, 0.4f, 1.2f);
                SpawnFireTrap(fireTrapPrefab, trg, "FireTrap_G_B4", new Vector3(199.0f, 0.25f, 0f), 2.5f, 0.4f, 1.2f);

                // ─────────────────────────────────────────────────────────────
                // VÙNG 3 — BA CON LẮC TỬ THẦN (x=203..226)
                // 3 SpikedBall treo từ trần (Ceiling_G_TempleDome x=199..232)
                // Tốc độ leo thang: 1.4 → 1.9 → 2.4 | Cánh tay thu dần: arm 7 → 6 → 5
                // Lệch pha nhau 1.0s — không bao giờ cả 3 ở đáy cùng lúc
                // ─────────────────────────────────────────────────────────────
                // SpikedBall 1 — chậm, biên độ rộng (dễ nhất) — đong đưa ~±5.4 ô ngang
                SpawnSpikedBall(spikedBallPrefab, trg, "SpikedBall_G_1",
                    new Vector3(208.0f, 11.5f, 0f), 7.0f, 50f, 1.4f, 0.0f);
                // SpikedBall 2 — vừa, biên độ trung bình — đong đưa ~±4.6 ô ngang
                SpawnSpikedBall(spikedBallPrefab, trg, "SpikedBall_G_2",
                    new Vector3(215.0f, 11.5f, 0f), 6.0f, 50f, 1.9f, 1.0f);
                // SpikedBall 3 — nhanh, biên độ hẹp nhất — đong đưa ~±3.5 ô ngang (gần cúp nhất)
                SpawnSpikedBall(spikedBallPrefab, trg, "SpikedBall_G_3",
                    new Vector3(222.0f, 11.5f, 0f), 5.0f, 45f, 2.4f, 2.0f);

                // ─────────────────────────────────────────────────────────────
                // VÙNG 4 — KẸP THẦN (x=224..232)
                // 2 SpikeHead đập đối nhau ngay tại vùng có cúp — cúp x=227 nằm giữa chúng
                // Guard_L (x=224.5) → tấn công phải đến x=226.5 | Guard_R (x=230.5) → tấn công trái đến x=228.5
                // "Cửa sổ sống" ~0.3–0.5s khi Guard_L rút về, Guard_R chưa phóng
                // Gai sàn x=224 buộc phải nhảy khi tiếp cận — không thể đứng im chờ nhịp
                // ─────────────────────────────────────────────────────────────
                SpawnSpikes(spikesPrefab, trg, "Spikes_G_FinalFloor", new Vector3(224.0f, 0.0f, 0f));
                // SpikeHead trái — canh từ trái, phóng vào cúp từ phía trái (retract 1.0s)
                SpawnSpikeHead(spikeHeadPrefab, trg, "SpikeHead_G_Guard_L",
                    new Vector3(224.5f, 1.9f, 0f), Vector2.right, 2.0f, 18f, 4f, 1.0f, 0.72f);
                // SpikeHead phải — canh từ phải, phóng vào cúp từ phía phải (retract 1.2s — lệch pha)
                SpawnSpikeHead(spikeHeadPrefab, trg, "SpikeHead_G_Guard_R",
                    new Vector3(230.5f, 1.9f, 0f), Vector2.left, 2.0f, 16f, 4f, 1.2f, 0.72f);

                // Đáy vực sâu KillZone kéo dài toàn map
                GameObject killZone = new GameObject("KillZone_Abyss");
                killZone.transform.SetParent(trg);
                killZone.transform.position = new Vector3(110f, -8f, 0f);
                killZone.tag = "Hazard";
                int trapsLayer = LayerMask.NameToLayer("Traps");
                killZone.layer = trapsLayer >= 0 ? trapsLayer : 10;
                BoxCollider2D killCol = killZone.AddComponent<BoxCollider2D>();
                killCol.isTrigger = true;
                killCol.size = new Vector2(275f, 4f);
                killZone.AddComponent<KillZone>();

                EditorUtility.DisplayProgressBar("One Hit Down", "Đặt Cam Cổ Vật [3/3], Anh đào và Cổng Thần...", 0.7f);

                // 6. --- 04. ITEMS & OBJECTIVES ---
                GameObject itemGroup = new GameObject("--- 04. ITEMS & OBJECTIVES ---");
                Transform ig = itemGroup.transform;

                LevelStartPoint startPoint = null;
                GameObject startPrefab = LoadPrefab(LevelStartPrefabPath);
                if (startPrefab != null)
                {
                    GameObject startGo = (GameObject)PrefabUtility.InstantiatePrefab(startPrefab);
                    startGo.transform.SetParent(ig);
                    startGo.transform.position = new Vector3(2.5f, 0f, 0f);
                    startPoint = startGo.GetComponentInChildren<LevelStartPoint>(true);
                }

                ExitGate exitGate = null;
                GameObject exitPrefab = LoadPrefab(ExitGatePrefabPath);
                if (exitPrefab != null)
                {
                    GameObject exitGo = (GameObject)PrefabUtility.InstantiatePrefab(exitPrefab);
                    exitGo.transform.SetParent(ig);
                    // Căn chỉnh cúp Cổng Thần nằm khít trên mặt sàn y = 0 ở cuối đại điện Chặng G
                    SpriteRenderer gateSr = exitGo.GetComponentInChildren<SpriteRenderer>();
                    float exitY = 1.41f;
                    if (gateSr != null)
                    {
                        exitY = -gateSr.bounds.min.y;
                    }
                    // Di chuyển cúp Cổng Thần sang vùng Ngai Thần cuối PA2 tại x = 227.0f
                    exitGo.transform.position = new Vector3(227.0f, exitY, 0f);
                    exitGate = exitGo.GetComponentInChildren<ExitGate>(true);
                }

                // 3 Quả Cam Cổ Vật Bắt Buộc [3/3] mở Cổng Thần Màn 4 (được phân bố đều dọc suốt chiều dài map):
                GameObject orangePrefab = LoadPrefab(OrangePrefabPath);

                // Trái 1: Cam Đáy Búa Tạ [Rock Head] (Nằm ngay dưới gầm khối tượng đá giữa trong chuỗi 3 búa Chặng A)
                SpawnFruit(orangePrefab, ig, "Fruit_Orange_Relic_1", new Vector3(13.65f, 0.8f, 0f), true);

                // Trái 2: Cam Bệ Sụt Lún Chặng B (Treo lơ lửng giữa khoảng không 2 bệ sụt tại x = 41.75, y = 1.6)
                SpawnFruit(orangePrefab, ig, "Fruit_Orange_Relic_2", new Vector3(41.75f, 1.6f, 0f), true);

                // Trái 3: Cam Lò Lửa Phun (Nằm ở khoảng an toàn giữa 2 cụm lò lửa Chặng E tại x = 138.5, y = 2.0)
                SpawnFruit(orangePrefab, ig, "Fruit_Orange_Relic_3", new Vector3(138.5f, 2.0f, 0f), true);

                // Quả Anh đào thưởng phụ:
                GameObject cherriesPrefab = LoadPrefab(CherriesPrefabPath);
                // Cherries 1: Trên bệ di chuyển giữa vực Chặng C
                SpawnFruit(cherriesPrefab, ig, "Fruit_Cherries_Bonus_1", new Vector3(62.5f, 5.5f, 0f), false);
                // Cherries 2: Đỉnh cột mỏ neo Chặng F
                SpawnFruit(cherriesPrefab, ig, "Fruit_Cherries_Bonus_2", new Vector3(169.5f, 6.2f, 0f), false);

                EditorUtility.DisplayProgressBar("One Hit Down", "Trang trí kiến trúc điện thờ đá cổ (Decorations & Dressing)...", 0.8f);
                BuildSanctuaryDecorations();

                EditorUtility.DisplayProgressBar("One Hit Down", "Liên kết Core Managers...", 0.85f);

                // 7. --- 00. CORE MANAGERS ---
                GameObject coreGroup = new GameObject("--- 00. CORE MANAGERS ---");

                AudioManager audioMgr = null;
                GameObject audioPrefab = LoadPrefab(AudioManagerPrefabPath);
                if (audioPrefab != null)
                {
                    GameObject audioGo = (GameObject)PrefabUtility.InstantiatePrefab(audioPrefab);
                    audioGo.transform.SetParent(coreGroup.transform);
                    audioMgr = audioGo.GetComponent<AudioManager>();
                }

                GameManager gm = null;
                HUDController hud = null;
                PauseMenu pauseMenu = null;
                IrisTransition iris = null;
                GameObject coreRigPrefab = LoadPrefab(CoreRigPrefabPath);
                if (coreRigPrefab != null)
                {
                    GameObject coreRigGo = (GameObject)PrefabUtility.InstantiatePrefab(coreRigPrefab);
                    coreRigGo.transform.SetParent(coreGroup.transform);
                    gm = coreRigGo.GetComponentInChildren<GameManager>(true);
                    hud = coreRigGo.GetComponentInChildren<HUDController>(true);
                    pauseMenu = coreRigGo.GetComponentInChildren<PauseMenu>(true);
                    iris = coreRigGo.GetComponentInChildren<IrisTransition>(true);
                }

                if (gm != null)
                {
                    SerializedObject gmSo = new SerializedObject(gm);
                    gmSo.FindProperty("startPoint").objectReferenceValue = startPoint;
                    gmSo.FindProperty("exitGate").objectReferenceValue = exitGate;

                    GameObject p1Prefab = LoadPrefab(Player1PrefabPath);
                    GameObject p2Prefab = LoadPrefab(Player2PrefabPath);
                    GameObject tetherPrefab = LoadPrefab(SoulTetherPrefabPath);
                    if (p1Prefab != null) gmSo.FindProperty("player1Prefab").objectReferenceValue = p1Prefab.GetComponent<PlayerController>();
                    if (p2Prefab != null) gmSo.FindProperty("player2Prefab").objectReferenceValue = p2Prefab.GetComponent<PlayerController>();
                    if (tetherPrefab != null) gmSo.FindProperty("soulTetherPrefab").objectReferenceValue = tetherPrefab.GetComponent<SoulTether>();

                    gmSo.FindProperty("levelIndexOverride").intValue = 4; // Màn 4
                    gmSo.FindProperty("totalRelicsRequired").intValue = 3; // Đúng 3 Cam cổ vật
                    gmSo.FindProperty("respawnDelay").floatValue = 0.18f;  // Hồi sinh tức thì < 0.2s

                    gmSo.FindProperty("mainCamera").objectReferenceValue = camCtrl;
                    gmSo.FindProperty("hudController").objectReferenceValue = hud;
                    gmSo.FindProperty("pauseMenu").objectReferenceValue = pauseMenu;
                    gmSo.FindProperty("irisTransition").objectReferenceValue = iris;
                    gmSo.FindProperty("audioManager").objectReferenceValue = audioMgr;
                    gmSo.ApplyModifiedProperties();
                }
                else
                {
                    Debug.LogWarning($"{LogTag} Không tìm thấy GameManager trong CoreRig!");
                }

                // 8. Lưu Scene và đăng ký Build Settings (chèn đúng vị trí sau Level_03)
                EditorSceneManager.MarkSceneDirty(scene);
                bool saved = EditorSceneManager.SaveScene(scene, ScenePath);
                RegisterInBuildSettings(ScenePath);
                AssetDatabase.SaveAssets();
                AssetDatabase.Refresh();

                if (saved && !Application.isBatchMode)
                {
                    EditorSceneManager.OpenScene(ScenePath, OpenSceneMode.Single);
                }

                EditorUtility.ClearProgressBar();
                Debug.Log(saved
                    ? $"{LogTag} HOÀN TẤT DỰNG SCENE TẠI: {ScenePath}"
                    : $"{LogTag} LỖI: không lưu được Scene {ScenePath}");
                return saved;
            }
            catch (Exception ex)
            {
                EditorUtility.ClearProgressBar();
                Debug.LogError($"[Level04SceneBuilder] LỖI KHI DỰNG SCENE LEVEL_04: {ex.Message}\n{ex.StackTrace}");
                return false;
            }
        }

        #region Spawn helpers

        private static void SpawnRockHead(GameObject prefab, Transform parent, string name, Vector3 pos,
            float detectionWidth = 2.5f, float detectionDistance = 6.5f, float reactionDelay = 0.25f, float slamSpeed = 18f, float retractSpeed = 4f,
            bool autoCycle = false, float initialDelay = 0f, float cyclePeriod = 3.0f)
        {
            if (prefab == null) return;
            GameObject rh = (GameObject)PrefabUtility.InstantiatePrefab(prefab);
            rh.name = name;
            rh.transform.SetParent(parent);
            rh.transform.position = pos;

            RockHeadTrap trap = rh.GetComponent<RockHeadTrap>();
            if (trap != null)
            {
                SerializedObject so = new SerializedObject(trap);
                so.FindProperty("detectionWidth").floatValue = detectionWidth;
                so.FindProperty("detectionDistance").floatValue = detectionDistance;
                so.FindProperty("reactionDelay").floatValue = reactionDelay;
                so.FindProperty("slamSpeed").floatValue = slamSpeed;
                so.FindProperty("retractSpeed").floatValue = retractSpeed;
                so.FindProperty("autoCycle").boolValue = autoCycle;
                so.FindProperty("initialDelay").floatValue = initialDelay;
                so.FindProperty("cyclePeriod").floatValue = cyclePeriod;
                so.ApplyModifiedProperties();
            }
        }

        private static void SpawnSpikeHead(GameObject prefab, Transform parent, string name, Vector3 pos,
            Vector2 dashDirection, float dashDistance = 4f, float dashSpeed = 16f, float returnSpeed = 5f, float cycleDelay = 1.2f, float scale = 1f)
        {
            if (prefab == null) return;
            GameObject sh = (GameObject)PrefabUtility.InstantiatePrefab(prefab);
            sh.name = name;
            sh.transform.SetParent(parent);
            sh.transform.position = pos;
            if (scale != 1f)
            {
                sh.transform.localScale = new Vector3(scale, scale, 1f);
            }

            SpikeHeadTrap trap = sh.GetComponent<SpikeHeadTrap>();
            if (trap != null)
            {
                SerializedObject so = new SerializedObject(trap);
                so.FindProperty("dashDirection").vector2Value = dashDirection.normalized;
                so.FindProperty("dashDistance").floatValue = dashDistance;
                so.FindProperty("dashSpeed").floatValue = dashSpeed;
                so.FindProperty("returnSpeed").floatValue = returnSpeed;
                so.FindProperty("cycleDelay").floatValue = cycleDelay;
                so.ApplyModifiedProperties();
            }
        }

        private static void SpawnFanTrap(GameObject prefab, Transform parent, string name, Vector3 pos, Vector2 windDir, float windForce = 15f)
        {
            if (prefab == null) return;
            GameObject fan = (GameObject)PrefabUtility.InstantiatePrefab(prefab);
            fan.name = name;
            fan.transform.SetParent(parent);
            fan.transform.position = pos;

            FanTrap trap = fan.GetComponent<FanTrap>();
            if (trap != null)
            {
                SerializedObject so = new SerializedObject(trap);
                so.FindProperty("windDirection").vector2Value = windDir.normalized;
                so.FindProperty("windForce").floatValue = windForce;
                so.ApplyModifiedProperties();
            }

            // Xoay hình ảnh và vùng gió khớp hướng thổi ngang
            if (Mathf.Abs(windDir.x) > 0.5f)
            {
                float rotZ = windDir.x < 0 ? 90f : -90f;
                fan.transform.rotation = Quaternion.Euler(0f, 0f, rotZ);
            }
        }

        private static void SpawnMovingPlatform(GameObject prefab, Transform parent, string name, Vector3 pos,
            Vector2 startOffset, Vector2 moveOffset, float speed = 3.0f)
        {
            if (prefab == null) return;
            GameObject mp = (GameObject)PrefabUtility.InstantiatePrefab(prefab);
            mp.name = name;
            mp.transform.SetParent(parent);
            mp.transform.position = pos;

            MovingPlatform platform = mp.GetComponent<MovingPlatform>();
            if (platform != null)
            {
                SerializedObject so = new SerializedObject(platform);
                so.FindProperty("startOffset").vector2Value = startOffset;
                so.FindProperty("moveOffset").vector2Value = moveOffset;
                so.FindProperty("speed").floatValue = speed;
                so.ApplyModifiedProperties();
            }
        }

        private static void SpawnSpikes(GameObject prefab, Transform parent, string name, Vector3 pos, float rotZ = 0f)
        {
            if (prefab == null) return;
            GameObject sp = (GameObject)PrefabUtility.InstantiatePrefab(prefab);
            sp.name = name;
            sp.transform.SetParent(parent);
            sp.transform.position = pos;
            if (rotZ != 0f)
            {
                sp.transform.rotation = Quaternion.Euler(0f, 0f, rotZ);
            }
        }

        private static void SpawnSaw(GameObject prefab, Transform parent, string name, Vector3 pos, PatrolAxis axis, float speed, float range)
        {
            if (prefab == null) return;
            GameObject saw = (GameObject)PrefabUtility.InstantiatePrefab(prefab);
            saw.name = name;
            saw.transform.SetParent(parent);
            saw.transform.position = pos;

            SawSpinner spinner = saw.GetComponent<SawSpinner>();
            if (spinner == null) return;
            SerializedObject so = new SerializedObject(spinner);
            so.FindProperty("patrolMode").enumValueIndex = (int)PatrolMode.PingPong;
            so.FindProperty("patrolAxis").enumValueIndex = (int)axis;
            so.FindProperty("patrolSpeed").floatValue = speed;
            so.FindProperty("patrolRange").floatValue = range;
            so.ApplyModifiedProperties();
        }

        private static void SpawnDeathPit(GameObject prefab, Transform parent, string name, Vector3 pos)
        {
            if (prefab == null) return;
            GameObject dp = (GameObject)PrefabUtility.InstantiatePrefab(prefab);
            dp.name = name;
            dp.transform.SetParent(parent);
            dp.transform.position = pos;
        }

        private static void SpawnFireTrap(GameObject prefab, Transform parent, string name, Vector3 pos, float cooldown = 2f, float warning = 0.35f, float active = 1f)
        {
            if (prefab == null) return;
            GameObject fire = (GameObject)PrefabUtility.InstantiatePrefab(prefab);
            fire.name = name;
            fire.transform.SetParent(parent);
            fire.transform.position = pos;

            FireTrap trap = fire.GetComponent<FireTrap>();
            if (trap != null)
            {
                SerializedObject so = new SerializedObject(trap);
                so.FindProperty("cooldownTime").floatValue = cooldown;
                so.FindProperty("warningTime").floatValue = warning;
                so.FindProperty("activeTime").floatValue = active;
                so.ApplyModifiedProperties();
            }
        }

        private static void SpawnFallingPlatform(GameObject prefab, Transform parent, string name, Vector3 pos, float shakeDuration = 0.5f, bool permanent = false, float respawnDuration = 2.0f)
        {
            if (prefab == null) return;
            GameObject fp = (GameObject)PrefabUtility.InstantiatePrefab(prefab);
            fp.name = name;
            fp.transform.SetParent(parent);
            fp.transform.position = pos;

            FallingPlatform comp = fp.GetComponent<FallingPlatform>();
            if (comp != null)
            {
                SerializedObject so = new SerializedObject(comp);
                so.FindProperty("shakeDuration").floatValue = shakeDuration;
                so.FindProperty("isPermanentInRun").boolValue = permanent;
                so.FindProperty("respawnDuration").floatValue = respawnDuration;
                so.ApplyModifiedProperties();
            }
        }

        private static void SpawnSpikedBall(GameObject prefab, Transform parent, string name, Vector3 pos, float armLength = 8.0f, float maxAngle = 50f, float swingSpeed = 1.8f, float phaseOffset = 0f)
        {
            if (prefab == null) return;
            GameObject ball = (GameObject)PrefabUtility.InstantiatePrefab(prefab);
            ball.name = name;
            ball.transform.SetParent(parent);
            ball.transform.position = pos;

            SpikedBallPendulum comp = ball.GetComponent<SpikedBallPendulum>();
            if (comp != null)
            {
                SerializedObject so = new SerializedObject(comp);
                so.FindProperty("armLength").floatValue = armLength;
                so.FindProperty("maxAngle").floatValue = maxAngle;
                so.FindProperty("swingSpeed").floatValue = swingSpeed;
                so.FindProperty("phaseOffset").floatValue = phaseOffset;
                so.ApplyModifiedProperties();
            }
        }

        private static void SpawnTrampoline(GameObject prefab, Transform parent, string name, Vector3 pos, float bounceForce = 18.5f)
        {
            if (prefab == null) return;
            GameObject tramp = (GameObject)PrefabUtility.InstantiatePrefab(prefab);
            tramp.name = name;
            tramp.transform.SetParent(parent);
            tramp.transform.position = pos;

            TrampolineTrap comp = tramp.GetComponent<TrampolineTrap>();
            if (comp != null)
            {
                SerializedObject so = new SerializedObject(comp);
                so.FindProperty("bounceForce").floatValue = bounceForce;
                so.ApplyModifiedProperties();
            }
        }

        private static void SpawnFruit(GameObject prefab, Transform parent, string name, Vector3 pos, bool countsAsRelic)
        {
            if (prefab == null) return;
            GameObject fruit = (GameObject)PrefabUtility.InstantiatePrefab(prefab);
            fruit.name = name;
            fruit.transform.SetParent(parent);
            fruit.transform.position = pos;

            CollectibleItem item = fruit.GetComponent<CollectibleItem>();
            if (item != null)
            {
                SerializedObject so = new SerializedObject(item);
                so.FindProperty("countsAsRelic").boolValue = countsAsRelic;
                so.ApplyModifiedProperties();
            }
        }

        /// &lt;summary&gt;
        /// Sinh ArrowBooster tại vị trí pos với hướng và lực chỉ định.
        /// boostDirection sẽ được normalize trong ArrowBooster.Awake().
        /// &lt;/summary&gt;
        private static void SpawnArrowBooster(GameObject prefab, Transform parent, string name, Vector3 pos,
            Vector2 boostDirection, float boostForce = 16f, float reactivateDelay = 2.5f)
        {
            if (prefab == null) return;
            GameObject obj = (GameObject)PrefabUtility.InstantiatePrefab(prefab);
            obj.name = name;
            obj.transform.SetParent(parent);
            obj.transform.position = pos;

            OneHitDown.Traps.ArrowBooster comp = obj.GetComponent<OneHitDown.Traps.ArrowBooster>();
            if (comp != null)
            {
                SerializedObject so = new SerializedObject(comp);
                so.FindProperty("boostDirection").vector2Value = boostDirection.normalized;
                so.FindProperty("boostForce").floatValue = boostForce;
                so.FindProperty("reactivateDelay").floatValue = reactivateDelay;
                so.ApplyModifiedProperties();
            }
        }

        private static GameObject LoadPrefab(string path)
        {
            GameObject prefab = AssetDatabase.LoadAssetAtPath<GameObject>(path);
            if (prefab == null) Debug.LogWarning($"{LogTag} Không tìm thấy prefab: {path}");
            return prefab;
        }

        private static Sprite LoadSprite(string texturePath, string spriteName)
        {
            UnityEngine.Object[] assets = AssetDatabase.LoadAllAssetsAtPath(texturePath);
            if (assets == null) return null;
            foreach (UnityEngine.Object asset in assets)
            {
                if (asset is Sprite sprite && sprite.name == spriteName) return sprite;
            }
            return null;
        }

        private static Sprite LoadFirstSprite(string texturePath, string preferredName = null)
        {
            UnityEngine.Object[] assets = AssetDatabase.LoadAllAssetsAtPath(texturePath);
            if (assets == null || assets.Length == 0) return null;
            if (!string.IsNullOrEmpty(preferredName))
            {
                foreach (UnityEngine.Object asset in assets)
                {
                    if (asset is Sprite sprite && sprite.name == preferredName) return sprite;
                }
            }
            foreach (UnityEngine.Object asset in assets)
            {
                if (asset is Sprite sprite) return sprite;
            }
            return null;
        }

        #endregion

        #region Environment Dressing & Decorations (Level Art Màn 4)

        /// <summary>
        /// Trang trí kiến trúc điện thờ đá cổ (Sanctuary of Crushing Idols) thuần thị giác.
        /// NGUYÊN TẮC:
        /// - TUYỆT ĐỐI KHÔNG CÓ COLLIDER / TRIGGER (không làm thay đổi gameplay/vật lý).
        /// - Layer = 0 (Default), Tag = "Untagged".
        /// - Sorting Order âm (-20 đến -1) nằm sau nhân vật, bẫy và vật phẩm để giữ tầm nhìn thoáng và độ tương phản cao.
        /// - Tái sử dụng 100% tài nguyên có sẵn trong dự án (StoneInnerBricks, SteelPillarVert, SteelBeamHoriz, Chain, Box1/2).
        /// </summary>
        private static void BuildSanctuaryDecorations()
        {
            GameObject decorGroup = new GameObject("--- 05. DECORATIONS & DRESSING ---");
            Transform dg = decorGroup.transform;

            // 1. Tải sprites từ tài nguyên có sẵn
            Sprite innerBricksSprite = LoadSprite(TerrainPath, "Terrain (16x16)_StoneInnerBricks");
            Sprite pillarVertSprite = LoadSprite(TerrainPath, "Terrain (16x16)_SteelPillarVert");
            Sprite beamHorizSprite = LoadSprite(TerrainPath, "Terrain (16x16)_SteelBeamHoriz");
            Sprite chainSprite = LoadFirstSprite(PlatformChainPath, "Chain_0");
            Sprite box1Sprite = LoadFirstSprite(Box1Path, "Idle_0");
            Sprite box2Sprite = LoadFirstSprite(Box2Path, "Idle_0");

            // Tông màu kiến trúc đá tím trầm u tịch (tương phản nổi bật nhân vật và bẫy)
            Color brickColor = new Color(0.40f, 0.33f, 0.50f, 0.65f);
            Color pillarColor = new Color(0.68f, 0.60f, 0.78f, 0.85f);
            Color beamColor = new Color(0.62f, 0.55f, 0.72f, 0.85f);
            Color chainColor = new Color(0.75f, 0.70f, 0.82f, 0.90f);

            // A. TƯỜNG GẠCH ĐÁ CỔ CHÌM NỀN (Inner Bricks Alcoves - Sorting -20)
            GameObject alcovesGroup = new GameObject("01_Inner_Stone_Alcoves");
            alcovesGroup.transform.SetParent(dg);
            Action<string, float, float, float, float> makeAlcove = (name, xLeft, yBottom, w, h) =>
            {
                if (innerBricksSprite == null) return;
                GameObject go = new GameObject(name);
                go.transform.SetParent(alcovesGroup.transform);
                go.transform.position = new Vector3(xLeft + w * 0.5f, yBottom + h * 0.5f, 0f);
                go.layer = 0;
                SpriteRenderer sr = go.AddComponent<SpriteRenderer>();
                sr.sprite = innerBricksSprite;
                sr.drawMode = SpriteDrawMode.Tiled;
                sr.size = new Vector2(w, h);
                sr.sortingOrder = -20;
                sr.color = brickColor;
            };

            // B. CỘT TRỤ & DẦM ĐÀ KIẾN TRÚC ĐIỆN THỜ (Pillars & Beams - Sorting -12..-11)
            GameObject pillarsGroup = new GameObject("02_Architectural_Pillars_And_Beams");
            pillarsGroup.transform.SetParent(dg);
            Action<string, float, float, float> makePillar = (name, xLeft, yBottom, h) =>
            {
                if (pillarVertSprite == null) return;
                GameObject go = new GameObject(name);
                go.transform.SetParent(pillarsGroup.transform);
                go.transform.position = new Vector3(xLeft + 0.5f, yBottom + h * 0.5f, 0f);
                go.layer = 0;
                SpriteRenderer sr = go.AddComponent<SpriteRenderer>();
                sr.sprite = pillarVertSprite;
                sr.drawMode = SpriteDrawMode.Tiled;
                sr.size = new Vector2(1f, h);
                sr.sortingOrder = -12;
                sr.color = pillarColor;
            };

            Action<string, float, float, float> makeBeam = (name, xLeft, yBottom, w) =>
            {
                if (beamHorizSprite == null) return;
                GameObject go = new GameObject(name);
                go.transform.SetParent(pillarsGroup.transform);
                go.transform.position = new Vector3(xLeft + w * 0.5f, yBottom + 0.5f, 0f);
                go.layer = 0;
                SpriteRenderer sr = go.AddComponent<SpriteRenderer>();
                sr.sprite = beamHorizSprite;
                sr.drawMode = SpriteDrawMode.Tiled;
                sr.size = new Vector2(w, 1f);
                sr.sortingOrder = -11;
                sr.color = beamColor;
            };

            // C. MẮT XÍCH SẮT TREO CỔ (Hanging Chains - Sorting -5)
            GameObject chainsGroup = new GameObject("03_Temple_Hanging_Chains");
            chainsGroup.transform.SetParent(dg);
            Action<string, float, float, float> makeChain = (name, x, yTop, h) =>
            {
                if (chainSprite == null) return;
                GameObject go = new GameObject(name);
                go.transform.SetParent(chainsGroup.transform);
                go.transform.position = new Vector3(x, yTop - h * 0.5f, 0f);
                go.layer = 0;
                SpriteRenderer sr = go.AddComponent<SpriteRenderer>();
                sr.sprite = chainSprite;
                sr.drawMode = SpriteDrawMode.Tiled;
                sr.size = new Vector2(0.375f, h);
                sr.sortingOrder = -5;
                sr.color = chainColor;
            };

            // D. CỔ VẬT & RƯƠNG ĐÁ PHONG HÓA (Sanctuary Props - Sorting -1)
            GameObject propsGroup = new GameObject("04_Sanctuary_Props");
            propsGroup.transform.SetParent(dg);
            Action<string, Sprite, Vector3> makeProp = (name, sp, pos) =>
            {
                if (sp == null) return;
                GameObject go = new GameObject(name);
                go.transform.SetParent(propsGroup.transform);
                go.transform.position = pos;
                go.layer = 0;
                SpriteRenderer sr = go.AddComponent<SpriteRenderer>();
                sr.sprite = sp;
                sr.sortingOrder = -1;
            };

            // --- BỐ TRÍ CHI TIẾT TỪNG CHẶNG THEO BỐI CẢNH THÁNH ĐƯỜNG CỔ ---
            // [CHẶNG A: Xuất phát & 3 Tượng Đá (x: 0..34)]
            makeAlcove("Alcove_A_Start", 0f, 0f, 19f, 12f);
            makePillar("Pillar_A_GateLeft", 0f, 0f, 13f);
            makePillar("Pillar_A_PreHammer", 8.5f, 0f, 8.5f);
            makePillar("Pillar_A_PostHammer", 18.5f, 0f, 8.5f);
            makeBeam("Beam_A_CeilingTrim", 9f, 8.0f, 9.5f);
            makeChain("Chain_A_Left", 9.5f, 8.5f, 3.5f);
            makeChain("Chain_A_Right", 17.5f, 8.5f, 3.5f);
            makePillar("Pillar_Abyss_Ruin1", 23.5f, -6f, 5f);
            makePillar("Pillar_Abyss_Ruin2", 30.5f, -6f, 5f);
            makeProp("Prop_A_CrateStart1", box1Sprite, new Vector3(0.8f, 0.8f, 0f));
            makeProp("Prop_A_CrateStart2", box2Sprite, new Vector3(1.6f, 0.8f, 0f));

            // [CHẶNG B: Hố Chông & Bệ Sụt Lún (x: 35..48)]
            makeAlcove("Alcove_B_Spikes", 35f, -2.5f, 13f, 11f);
            makePillar("Pillar_B_Entrance", 35f, 0f, 8.5f);
            makePillar("Pillar_B_PitLeft", 37f, -2.5f, 11f);
            makePillar("Pillar_B_PitRight", 46.5f, -2.5f, 11f);
            makePillar("Pillar_B_Ledge", 48f, 0f, 8.5f);
            makeBeam("Beam_B_CeilingTrim", 35f, 8.0f, 13f);
            makeChain("Chain_B_Left", 37.0f, 8.5f, 2.5f);
            makeChain("Chain_B_Right", 46.5f, 8.5f, 2.5f);

            // [VỰC SÂU 3 BỆ DI CHUYỂN SO LE (x: 49..75)]
            makePillar("Pillar_Vực_Tower1", 54.5f, -6f, 15f);
            makePillar("Pillar_Vực_Tower2", 62.5f, -6f, 17f);
            makePillar("Pillar_Vực_Tower3", 70.5f, -6f, 19f);
            makeChain("Chain_MovingPlatform_1", 54.5f, 14f, 11f);
            makeChain("Chain_MovingPlatform_2", 62.5f, 15f, 10f);
            makeChain("Chain_MovingPlatform_3", 70.5f, 16f, 8f);

            // [CHẶNG C: Khe Hẹp Kép Spike Head (x: 76..100)]
            makeAlcove("Alcove_C_TemplePass", 76f, 5f, 24f, 8.5f);
            makePillar("Pillar_C_Start", 76f, 5f, 8.5f);
            makePillar("Pillar_C_Middle", 88f, 5f, 8.5f);
            makePillar("Pillar_C_End", 100f, 5f, 8.5f);
            makeBeam("Beam_C_CeilingTrim", 78f, 13.0f, 20f);
            makeChain("Chain_C_Left", 79.0f, 13.5f, 4f);
            makeChain("Chain_C_Right", 97.0f, 13.5f, 4f);
            makeProp("Prop_C_Crate1", box2Sprite, new Vector3(77.2f, 5.8f, 0f));

            // [CHẶNG D: Đại Điện Con Lắc Cầu Gai & Bạt Nhún Lò Xo (x: 101..128)]
            makeAlcove("Alcove_D_PendulumHall", 101f, 0f, 27f, 12f);
            makePillar("Pillar_D_Entrance", 101f, 0f, 12f);
            makePillar("Pillar_D_ArchLeft", 113.5f, 0f, 10f);
            makePillar("Pillar_D_ArchRight", 127.5f, 0f, 10f);
            makeBeam("Beam_D_ArchTrim", 114f, 9.5f, 13.5f);
            makeChain("Chain_D_Left", 114.5f, 10.0f, 3.5f);
            makeChain("Chain_D_Right", 126.5f, 10.0f, 3.5f);
            makeProp("Prop_D_CrateDrop", box1Sprite, new Vector3(102.5f, 0.8f, 0f));

            // [CHẶNG E: Hành Lang Lò Lửa (x: 132..154)]
            makeAlcove("Alcove_E_FireForge", 132f, 0f, 22f, 8.5f);
            makePillar("Pillar_E_Start", 132f, 0f, 9f);
            makePillar("Pillar_E_RestIsland", 145f, 0f, 9f);
            makePillar("Pillar_E_ExitLedge", 154f, 0f, 9f);
            makeProp("Prop_E_RelicCrate", box1Sprite, new Vector3(146.5f, 0.8f, 0f));

            // [CHẶNG F: Vực Đu Dây Cột Mỏ Neo (x: 155..175)]
            makePillar("Pillar_F_AbyssBase1", 160f, -6f, 14f);
            makePillar("Pillar_F_AbyssBase2", 169f, -6f, 16f);
            makeChain("Chain_F_BridgePlatform", 156.5f, 11f, 8.5f);
            makeChain("Chain_F_ExitPlatform", 173.0f, 12f, 7.5f);

            // [CHẶNG G: Đại Điện Cổng Thần Tối Cao (x: 176..220)]
            makeAlcove("Alcove_G_GrandSanctum", 176f, 0f, 44f, 12f);
            makePillar("Pillar_G_Entrance", 176f, 0f, 12f);
            makePillar("Pillar_G_PreIdols", 198.5f, 0f, 10f);
            makePillar("Pillar_G_PostIdols", 210.5f, 0f, 10f);
            makePillar("Pillar_G_AltarBackdrop", 218.5f, 0f, 13f);
            makeBeam("Beam_G_DomeTrim", 199f, 9.5f, 11.5f);
            makeChain("Chain_G_DomeLeft", 199.5f, 10.0f, 4f);
            makeChain("Chain_G_DomeRight", 209.5f, 10.0f, 4f);
            makeProp("Prop_G_AltarChest1", box1Sprite, new Vector3(217.5f, 0.8f, 0f));
            makeProp("Prop_G_AltarChest2", box2Sprite, new Vector3(218.4f, 0.8f, 0f));
        }

        #endregion

        #region Terrain Builder

        /// <summary>
        /// Dựng khối đá điện thờ vững chắc có collider Layer Ground (8) và SpriteRenderer Tiled.
        /// </summary>
        private static void BuildStoneBlock(Transform parent, string name, int startX, int endX, float surfaceY, float bottomY, Sprite stoneSprite)
        {
            float width = endX - startX + 1;
            float height = surfaceY - bottomY;

            GameObject block = new GameObject(name);
            block.transform.SetParent(parent);
            block.transform.position = new Vector3(startX + width / 2f, surfaceY - height / 2f, 0f);
            block.layer = 8; // Layer 8: Ground

            BoxCollider2D col = block.AddComponent<BoxCollider2D>();
            col.size = new Vector2(width, height);

            if (stoneSprite != null)
            {
                SpriteRenderer sr = block.AddComponent<SpriteRenderer>();
                sr.sprite = stoneSprite;
                sr.drawMode = SpriteDrawMode.Tiled;
                sr.tileMode = SpriteTileMode.Continuous;
                sr.size = new Vector2(width, height);
                sr.sortingOrder = 1;
            }
        }

        #endregion

        /// <summary>Thêm Level_04 vào Build Settings, chèn ngay sau Level_03 và trước Level_05.</summary>
        private static void RegisterInBuildSettings(string scenePath)
        {
            EditorBuildSettingsScene[] scenes = EditorBuildSettings.scenes;
            foreach (EditorBuildSettingsScene existing in scenes)
            {
                if (existing.path == scenePath)
                {
                    existing.enabled = true;
                    EditorBuildSettings.scenes = scenes;
                    return;
                }
            }

            int insertAt = scenes.Length;
            for (int i = 0; i < scenes.Length; i++)
            {
                if (scenes[i].path.EndsWith("Level_03.unity"))
                {
                    insertAt = i + 1;
                    break;
                }
            }

            EditorBuildSettingsScene[] result = new EditorBuildSettingsScene[scenes.Length + 1];
            Array.Copy(scenes, 0, result, 0, insertAt);
            result[insertAt] = new EditorBuildSettingsScene(scenePath, true);
            Array.Copy(scenes, insertAt, result, insertAt + 1, scenes.Length - insertAt);
            EditorBuildSettings.scenes = result;
        }

        /// <summary>Điểm vào batchmode: -executeMethod OneHitDown.EditorTools.Level04SceneBuilder.BuildFromCommandLine</summary>
        public static void BuildFromCommandLine()
        {
            bool ok = BuildSceneInternal();
            EditorApplication.Exit(ok ? 0 : 1);
        }
    }
}
#endif
