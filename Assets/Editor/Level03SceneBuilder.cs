// ====================================================================================================
// SCRIPT UNITY EDITOR: XÂY DỰNG CHUẨN XÁC 100% SCENE MÀN 3 'Assets/Scenes/Level_03.unity'
// BẢN CẢI TIẾN THẨM MỸ & KỸ THUẬT (ART & TECH ART UPGRADE):
// "MÀN 3: HẦM MỘ BĂNG LÃNH & VẠC LỬA" (Catacombs of Ice & Ember) — DÀI 200 UNITS (3200 PX, PPU = 16)
//
// NGUYÊN TẮC CỐT LÕI (TUÂN THỦ 100% GEMINI.MD & SCHEMA_CHI_TIET.MD):
// 1. CHỈ DÙNG ASSET ĐƯỢC PHÂN CHO MÀN 3 TẠI 'Assets/Art/' (PA1_Terrain, PA1_Background/Gray, Sand Mud Ice, Fire, Spikes, Spiked Ball, Fruits, Boxes).
// 2. TUYỆT ĐỐI KHÔNG TẠO SPRITE THỦ CÔNG / PROCEDURAL (ZERO FAKE ASSETS).
// 3. TOÀN BỘ 6 CƠ QUAN MODULE 3 ĐƯỢC LẤY TRỰC TIẾP TỪ 'Assets/Prefabs/Traps/'.
// 4. PREFAB CHÍNH THỨC: FireTrap, SpikedBall, MovingPlatform, Fruit_Kiwi, Fruit_Strawberry, ExitGate, LevelStart, CoreRig.
// 5. ĐỒNG BỘ 100% VỚI BỘ 11 ẢNH CẢI TIẾN TRONG 'Anh_Minh_Hoa_Bao_Cao/màn 3/':
//    - Vòm Trần Hầm Mộ liền mạch (Y = 16..20) kết hợp Trụ Thép (Steel Pillars) và Dầm Thép (Steel Beams).
//    - Khối Băng 9-Slice (48x48, border 16px) giữ nguyên viền đen sắc nét và mặt tuyết phản quang.
//    - Khối Đá 9-Slice điểm xuyết các cụm gạch đá lẻ (Stone Inner Bricks 32x32) từ Terrain (16x16).png.
//    - Hốc Vạc Lửa âm tường (Recessed Fire Alcoves), Đường ray mắt xích (Chain.png) cho Bệ Nâng & Bệ Treo.
//
// Menu Editor: Tools -> One Hit Down -> Build Level 03 Scene (Catacombs of Ice & Ember)
// ====================================================================================================

#if UNITY_EDITOR
using System;
using System.Collections.Generic;
using System.IO;
using OneHitDown.Core;
using OneHitDown.Level;
using OneHitDown.Player;
using OneHitDown.Traps;
using TMPro;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEditor.U2D.Sprites;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace OneHitDown.EditorTools
{
    public static class Level03SceneBuilder
    {
        private const string SceneDir = "Assets/Scenes";
        private const string ScenePath = "Assets/Scenes/Level_03.unity";
        private const string PrefabsTrapsDir = "Assets/Prefabs/Traps";
        private const string PrefabsDir = "Assets/Prefabs";

        // Asset paths chính thức của dự án (Màn 3)
        private const string TerrainTexturePath = "Assets/Art/02_MoiTruong/PA1_Terrain/Terrain (16x16).png";
        private const string IceTexturePath = "Assets/Art/03_Bay/PA1_Traps/Sand Mud Ice/Sand Mud Ice (16x6).png";
        private const string BackgroundTexturePath = "Assets/Art/02_MoiTruong/PA1_Background/Gray.png";
        private const string SpikesTexturePath = "Assets/Art/03_Bay/PA1_Traps/Spikes/Idle.png";
        private const string PlatformChainPath = "Assets/Art/03_Bay/PA1_Traps/Platforms/Chain.png";
        private const string KiwiPath = "Assets/Art/04_VatPham_dungOrkhong/PA1_Items/Fruits/Kiwi.png";
        private const string StrawberryPath = "Assets/Art/04_VatPham_dungOrkhong/PA1_Items/Fruits/Strawberry.png";
        private const string Box1Path = "Assets/Art/04_VatPham_dungOrkhong/PA1_Items/Boxes/Box1/Idle.png";
        private const string Box3Path = "Assets/Art/04_VatPham_dungOrkhong/PA1_Items/Boxes/Box3/Idle.png";

        // --- Định nghĩa các vùng Sprite chuẩn từ Terrain (16x16).png (352x176 px, gốc dưới-trái của Unity) ---
        // 1. Khối đá 9-slice (48x48 góc trên-trái: x=0..48, y=128..176, border 16px)
        private const string StoneBlockSpriteName = "Terrain (16x16)_StoneBlock";
        private static readonly Rect StoneBlockRect = new Rect(0f, 128f, 48f, 48f);
        private const float SliceBorder16 = 16f;

        // 2. Cụm gạch đá lẻ trang trí bên trong lòng khối đá (32x32 tại x=48..80, y=144..176)
        private const string StoneInnerBrickSpriteName = "Terrain (16x16)_StoneInnerBricks";
        private static readonly Rect StoneInnerBrickRect = new Rect(48f, 144f, 32f, 32f);

        // 3. Dầm thép ngang 9-slice (48x16 tại x=192..240, y=96..112, border trái/phải 16px)
        private const string SteelBeamHorizSpriteName = "Terrain (16x16)_SteelBeamHoriz";
        private static readonly Rect SteelBeamHorizRect = new Rect(192f, 96f, 48f, 16f);

        // 4. Trụ thép dọc 9-slice (16x48 tại x=240..256, y=64..112, border trên/dưới 16px)
        private const string SteelPillarVertSpriteName = "Terrain (16x16)_SteelPillarVert";
        private static readonly Rect SteelPillarVertRect = new Rect(240f, 64f, 16f, 48f);

        // 5. Khối thép vuông 2x2 (32x32 tại x=208..240, y=64..96)
        private const string SteelBlock2x2SpriteName = "Terrain (16x16)_SteelBlock2x2";
        private static readonly Rect SteelBlock2x2Rect = new Rect(208f, 64f, 32f, 32f);

        // 6. Thanh bệ mỏng One-Way vàng kim (48x16 tại x=272..320, y=160..176) & xám (x=272..320, y=128..144)
        private const string OneWayGoldSpriteName = "Terrain (16x16)_OneWayGold";
        private static readonly Rect OneWayGoldRect = new Rect(272f, 160f, 48f, 16f);
        private const string OneWayGreySpriteName = "Terrain (16x16)_OneWayGrey";
        private static readonly Rect OneWayGreyRect = new Rect(272f, 128f, 48f, 16f);

        // --- Định nghĩa Khối Băng 9-Slice chuẩn từ Sand Mud Ice (16x6).png (176x80 px, gốc dưới-trái Unity) ---
        // Khối băng 48x48 nằm ở x=128..176, y=32..80 (3x3 tiles có viền đen sắc nét & mặt tuyết trắng trên đỉnh)
        private const string IceBlock9SliceSpriteName = "Sand Mud Ice (16x6)_IceBlock9Slice";
        private static readonly Rect IceBlock9SliceRect = new Rect(128f, 32f, 48f, 48f);

        private static Sprite stoneBlockSprite;
        private static Sprite stoneInnerBrickSprite;
        private static Sprite steelBeamHorizSprite;
        private static Sprite steelPillarVertSprite;
        private static Sprite steelBlock2x2Sprite;
        private static Sprite oneWayGoldSprite;
        private static Sprite oneWayGreySprite;
        private static Sprite iceBlock9SliceSprite;

        [MenuItem("Tools/One Hit Down/Build Level 03 Scene (Catacombs of Ice & Ember)", false, 30)]
        public static void BuildLevel03Menu()
        {
            BuildLevel03Scene(openScene: true);
        }

        [InitializeOnLoadMethod]
        private static void OnProjectLoaded()
        {
            EditorApplication.delayCall += () =>
            {
                if (!File.Exists(ScenePath))
                {
                    Debug.Log("<b>[Level03SceneBuilder]</b> Chưa có Scene Level_03.unity. Đang tự động tạo hoàn chỉnh...");
                    BuildLevel03Scene(openScene: false);
                }
            };
        }

        /// <summary>
        /// Tạo mới hoàn toàn Scene Level_03.unity đồng bộ 100% với bộ 11 ảnh cải tiến Màn 3.
        /// </summary>
        public static void BuildLevel03Scene(bool openScene = true)
        {
            // 0. An toàn: xác nhận trước khi xóa/dựng lại + sao lưu Scene hiện có.
            if (!Level03BuildSafety.ConfirmDestructiveRebuild())
            {
                Debug.Log("[Level03SceneBuilder] Người dùng đã hủy thao tác dựng lại Scene.");
                return;
            }

            if (!Level03BuildSafety.BackupBeforeBuild(ScenePath))
            {
                Debug.LogError("[Level03SceneBuilder] Sao lưu Scene thất bại. Hủy dựng để bảo toàn dữ liệu.");
                return;
            }

            // 0b. Chặn dựng khi thiếu prefab chính thức.
            List<string> missingPrefabs = FindMissingPrefabs();
            if (!Level03BuildSafety.ReportMissingPrefabs(missingPrefabs))
            {
                return;
            }

            try
            {
                EditorUtility.DisplayProgressBar("Level 03 - Build Scene", "Khởi tạo & cắt Sprite 9-Slice chuẩn...", 0.05f);
                EnsureDirectory(SceneDir);

                // 1. Đảm bảo toàn bộ Sprite 9-Slice và Detail Sprites được khai báo trong TextureImporter
                stoneBlockSprite = EnsureExtraSprite(TerrainTexturePath, StoneBlockSpriteName, StoneBlockRect, new Vector4(SliceBorder16, SliceBorder16, SliceBorder16, SliceBorder16));
                stoneInnerBrickSprite = EnsureExtraSprite(TerrainTexturePath, StoneInnerBrickSpriteName, StoneInnerBrickRect, Vector4.zero);
                steelBeamHorizSprite = EnsureExtraSprite(TerrainTexturePath, SteelBeamHorizSpriteName, SteelBeamHorizRect, new Vector4(SliceBorder16, 0f, SliceBorder16, 0f));
                steelPillarVertSprite = EnsureExtraSprite(TerrainTexturePath, SteelPillarVertSpriteName, SteelPillarVertRect, new Vector4(0f, SliceBorder16, 0f, SliceBorder16));
                steelBlock2x2Sprite = EnsureExtraSprite(TerrainTexturePath, SteelBlock2x2SpriteName, SteelBlock2x2Rect, Vector4.zero);
                oneWayGoldSprite = EnsureExtraSprite(TerrainTexturePath, OneWayGoldSpriteName, OneWayGoldRect, new Vector4(SliceBorder16, 0f, SliceBorder16, 0f));
                oneWayGreySprite = EnsureExtraSprite(TerrainTexturePath, OneWayGreySpriteName, OneWayGreyRect, new Vector4(SliceBorder16, 0f, SliceBorder16, 0f));
                iceBlock9SliceSprite = EnsureExtraSprite(IceTexturePath, IceBlock9SliceSpriteName, IceBlock9SliceRect, new Vector4(SliceBorder16, SliceBorder16, SliceBorder16, SliceBorder16));

                if (stoneBlockSprite == null)
                {
                    Debug.LogError("[Level03SceneBuilder] Không tạo được sprite khối đá 9-slice từ Terrain (16x16).png. Hủy dựng Scene.");
                    return;
                }

                Sprite bgSprite = LoadFirstSprite(BackgroundTexturePath, "Gray_0");

                // 2. Tạo Scene sạch trong Editor
                Scene scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);

                // 3. Hierarchy phân nhóm quản lý theo đúng quy chuẩn
                GameObject envGroup = new GameObject("--- 01. ENVIRONMENT & BACKGROUND ---");
                GameObject terrainGroup = new GameObject("--- 02. TERRAIN & CATACOMB ARCHITECTURE ---");
                GameObject module3Group = new GameObject("--- 03. MODULE 3 PREFABS (CHINH THUC - TUYEN) ---");
                GameObject trapsGroup = new GameObject("--- 04. TRAPS & HAZARDS ---");
                GameObject relicsGroup = new GameObject("--- 05. RELICS & GOAL ---");
                GameObject labelsGroup = new GameObject("--- 07. HUD LABELS & SIGNS ---");

                // 4. Background xám Gray.png lặp toàn màn hình
                EditorUtility.DisplayProgressBar("Level 03 - Build Scene", "Tạo Background...", 0.15f);
                CreateBackground(envGroup.transform, bgSprite);

                // 5. Camera 2D theo dõi mượt mà
                EditorUtility.DisplayProgressBar("Level 03 - Build Scene", "Thiết lập Camera 2D...", 0.25f);
                CreateCamera2D(envGroup.transform);

                // 6. Player KHÔNG đặt sẵn trong Scene: CoreRig/GameManager tự spawn Player1/Player2 từ prefab.
                // Camera để target1/target2 null — GameManager gán qua CameraController.SetTargets() khi spawn.

                // 7. Địa hình đá 9-Slice, Vòm Trần Hầm Mộ, Trụ Thép và Họa tiết gạch lẻ
                EditorUtility.DisplayProgressBar("Level 03 - Build Scene", "Dựng Vòm Trần Hầm Mộ & Địa hình đá...", 0.50f);
                BuildAllStoneTerrainAndArchitecture(terrainGroup.transform);

                // 8. Các khối Sàn Băng IceRoad.prefab chính thức (9-Slice sắc nét, viền đen + mặt tuyết)
                EditorUtility.DisplayProgressBar("Level 03 - Build Scene", "Bố trí các Khối Băng 9-Slice IceRoad.prefab...", 0.65f);
                BuildAllIceBlocks(module3Group.transform);

                // 9. 5 Cơ quan Module 3 còn lại của Tuyên (Trampoline, FallingPlatform, Fan, DeathPit, Arrow)
                EditorUtility.DisplayProgressBar("Level 03 - Build Scene", "Bố trí 5 Cơ quan Module 3...", 0.75f);
                BuildModule3Gadgets(module3Group.transform);

                // 10. Traps & Hazards (Người 2) (Vạc Lửa chu kỳ 2s-1s, Chông Gai, Cầu Gai Con Lắc)
                EditorUtility.DisplayProgressBar("Level 03 - Build Scene", "Bố trí Vạc Lửa, Gai, Cầu Gai...", 0.85f);
                BuildTrapsAndHazards(trapsGroup.transform);

                // 11. Relics & Goal (Người 4) (Bệ Nâng X/Y có ray xích, Kiwi [3/3], Dâu Tây, Cúp Đích)
                EditorUtility.DisplayProgressBar("Level 03 - Build Scene", "Bố trí Bệ Nâng, Kiwi, Dâu Tây, Cúp Đích...", 0.92f);
                BuildRelicsAndGoal(relicsGroup.transform);

                // 12. Bảng hiệu hướng dẫn 5 chặng
                CreateHudLabels(labelsGroup.transform);

                // 13. Hạ tầng Core: LevelStart, KillZone, ExitGate, CoreRig
                EditorUtility.DisplayProgressBar("Level 03 - Build Scene", "Tích hợp hạ tầng Core (Start, KillZone, ExitGate, CoreRig)...", 0.95f);
                BuildCoreInfrastructure();

                // 14. Lưu và mở Scene
                EditorUtility.DisplayProgressBar("Level 03 - Build Scene", "Lưu Scene Level_03.unity...", 0.98f);
                bool saved = EditorSceneManager.SaveScene(scene, ScenePath);
                AssetDatabase.SaveAssets();
                AssetDatabase.Refresh();

                // Scene chuẩn còn lưu một số override có giá trị TRÙNG mặc định của prefab
                // (ví dụ m_FlipY = 0 của P4_DeathPit_Block2). Unity chỉ ghi override khi giá trị
                // thực sự khác, nên phải lệch -> lưu -> trả về -> lưu lần nữa để tái lập đúng scene chuẩn.
                if (saved)
                {
                    saved = ReapplyNoOpOverrides(scene, ScenePath);
                }

                if (saved)
                {
                    Debug.Log($"<b>[Level03SceneBuilder]</b> TẠO THÀNH CÔNG SCENE CẢI TIẾN: <color=green>{ScenePath}</color>");
                    if (openScene)
                    {
                        EditorSceneManager.OpenScene(ScenePath, OpenSceneMode.Single);
                    }
                    EditorUtility.DisplayDialog(
                        "One Hit Down - Màn 3 (Bản Nâng Cấp Thẩm Mỹ)",
                        $"Đã đồng bộ thành công 100% thiết kế cải tiến vào Scene:\n{ScenePath}\n\n" +
                        "★ Kiến trúc Vòm Trần Hầm Mộ liền mạch (Y=16..20) + Trụ Thép & Dầm Thép\n" +
                        "★ Khối Băng IceRoad.prefab cắt chuẩn 9-Slice (48x48) có viền đen sắc nét\n" +
                        "★ Khối Đá 9-Slice điểm xuyết cụm gạch lẻ (Inner Bricks) từ Terrain (16x16).png\n" +
                        "★ Hốc Vạc Lửa âm tường + Ray mắt xích cho Bệ Nâng & Bệ Treo One-Way\n" +
                        "★ Đầy đủ 6 Prefabs Module 3 chính thức & hạ tầng Core đầy đủ!",
                        "Tuyệt vời!"
                    );
                }
            }
            catch (Exception ex)
            {
                Debug.LogError($"[Level03SceneBuilder] Lỗi tạo Scene: {ex}");
                throw;
            }
            finally
            {
                EditorUtility.ClearProgressBar();
            }
        }

        #region Setup Core (Camera, Background, Player)

        /// <summary>
        /// Hạ tầng Core ở root: LevelStart, KillZone, ExitGate, CoreRig.
        /// CoreRig là instance prefab (đã có GameManager/CameraController/AudioManager/HUD bên trong).
        /// </summary>
        private static void BuildCoreInfrastructure()
        {
            // LevelStart: điểm xuất phát Màn 3 (đã có p1SpawnPoint/p2SpawnPoint cấu hình sẵn).
            GameObject startGo = InstantiatePrefab("LevelStart", null);
            if (startGo != null)
            {
                startGo.name = "LevelStart";
                startGo.transform.position = new Vector3(2.2f, 4.0f, 0f);
            }

            // KillZone: vùng chết trải hết chiều ngang màn.
            GameObject killZoneGo = new GameObject("KillZone");
            killZoneGo.tag = "Hazard";
            int trapsLayer = LayerMask.NameToLayer("Traps");
            if (trapsLayer >= 0) killZoneGo.layer = trapsLayer;
            killZoneGo.transform.position = new Vector3(100f, -4f, 0f);

            BoxCollider2D killCol = killZoneGo.AddComponent<BoxCollider2D>();
            killCol.size = new Vector2(250f, 4f);
            killCol.isTrigger = true;
            killZoneGo.AddComponent<KillZone>();

            // ExitGate được tạo trong BuildRelicsAndGoal (nhóm 05).

            // CoreRig: GameManager + CameraController + AudioManager + HUD.
            GameObject coreRigGo = InstantiatePrefab("CoreRig", null);
            if (coreRigGo == null) return;

            coreRigGo.name = "CoreRig";
            coreRigGo.transform.position = Vector3.zero;

            GameManager gm = coreRigGo.GetComponentInChildren<GameManager>(true);
            if (gm == null)
            {
                Debug.LogWarning("[Level03SceneBuilder] CoreRig không chứa GameManager — bỏ qua gán tham chiếu hạ tầng.");
                return;
            }

            SerializedObject gmSo = new SerializedObject(gm);
            gmSo.FindProperty("levelIndexOverride").intValue = 3;

            if (startGo != null)
            {
                LevelStartPoint startPoint = startGo.GetComponentInChildren<LevelStartPoint>(true);
                if (startPoint != null)
                {
                    gmSo.FindProperty("startPoint").objectReferenceValue = startPoint;
                }
            }

            // ExitGate đã được tạo trong BuildRelicsAndGoal — chỉ tìm lại để gán cho GameManager.
            ExitGate exitGate = UnityEngine.Object.FindAnyObjectByType<ExitGate>(FindObjectsInactive.Include);
            if (exitGate != null)
            {
                gmSo.FindProperty("exitGate").objectReferenceValue = exitGate;
            }

            CameraController cameraController = UnityEngine.Object.FindAnyObjectByType<CameraController>(FindObjectsInactive.Include);
            if (cameraController != null)
            {
                gmSo.FindProperty("mainCamera").objectReferenceValue = cameraController;
            }

            gmSo.ApplyModifiedPropertiesWithoutUndo();
            PrefabUtility.RecordPrefabInstancePropertyModifications(gm);
        }

        private static GameObject CreateCamera2D(Transform parent)
        {
            GameObject camGo = new GameObject("Main Camera");
            camGo.transform.SetParent(parent);
            camGo.transform.position = new Vector3(4.5f, 6.5f, -10f);
            camGo.tag = "MainCamera";

            Camera cam = camGo.AddComponent<Camera>();
            cam.orthographic = true;
            cam.orthographicSize = 6.5f;
            cam.clearFlags = CameraClearFlags.SolidColor;
            cam.backgroundColor = new Color(0.13f, 0.12f, 0.19f, 1f);
            cam.nearClipPlane = 0.3f;
            cam.farClipPlane = 1000f;

            camGo.AddComponent<AudioListener>();

            CameraController follow = camGo.AddComponent<CameraController>();
            SerializedObject so = new SerializedObject(follow);
            so.FindProperty("targetOrthoSize").floatValue = 6.5f;
            so.FindProperty("offset").vector3Value = new Vector3(0f, 2.2f, -10f);
            so.FindProperty("smoothSpeed").floatValue = 6f;
            so.FindProperty("minY").floatValue = 6.5f;
            so.FindProperty("maxY").floatValue = 13.5f;
            so.ApplyModifiedProperties();
            return camGo;
        }

        private static void CreateBackground(Transform parent, Sprite bgSprite)
        {
            if (bgSprite == null) return;
            GameObject bgGo = new GameObject("Background_Gray");
            bgGo.transform.SetParent(parent);
            bgGo.transform.position = new Vector3(100f, 10f, 10f);

            SpriteRenderer sr = bgGo.AddComponent<SpriteRenderer>();
            sr.sprite = bgSprite;
            sr.drawMode = SpriteDrawMode.Tiled;
            sr.size = new Vector2(230f, 28f);
            sr.sortingOrder = -50;
        }


        #endregion

        #region Terrain & Catacomb Architecture (Đá 9-Slice, Vòm Trần Hầm Mộ, Trụ Thép & Họa Tiết Gạch)

        private static void BuildAllStoneTerrainAndArchitecture(Transform parent)
        {
            GameObject ceilingGroup = new GameObject("01_Catacomb_Ceiling_Archways");
            ceilingGroup.transform.SetParent(parent);

            GameObject pillarsGroup = new GameObject("02_Steel_Pillars_And_Beams");
            pillarsGroup.transform.SetParent(parent);

            GameObject groundGroup = new GameObject("03_Stone_Ground_Platforms");
            groundGroup.transform.SetParent(parent);

            GameObject propsGroup = new GameObject("04_Dungeon_Crates_And_Chains");
            propsGroup.transform.SetParent(parent);

            // =========================================================================
            // A. HỆ THỐNG VÒM TRẦN HẦM MỘ LIỀN MẠCH (Y = 15..20 DỌC TOÀN BỘ 200 UNITS)
            // =========================================================================
            (string name, float x, float yBottom, float w, float h)[] ceilingSegments =
            {
                // Phần 1 (0..40)
                ("C1_EntranceArch",      0f,  17f, 6f,  3f),
                ("C1_HighVault1",        6f,  18f, 9f,  2f),
                ("C1_SpikeCeiling",     15f,  17f, 10f, 3f),
                ("C1_BerryVault",       25f,  18f, 10f, 2f),
                ("C1_DividerArch",      35f,  16f, 5f,  4f),

                // Phần 2 (40..80)
                ("C2_RunupCeiling",     40f,  17f, 8f,  3f),
                ("C2_Kiwi1Vault",       48f,  18f, 7f,  2f),
                ("C2_SpikeCeiling",     55f,  17f, 8f,  3f),
                ("C2_TrampolineVault",  63f,  18f, 11f, 2f),
                ("C2_DividerArch",      74f,  16f, 6f,  4f),

                // Phần 3 (80..120)
                ("C3_LakeEntryArch",    80f,  17f, 6f,  3f),
                ("C3_MovingX_Vault",    86f,  18f, 9f,  2f),
                ("C3_SpikeCeiling",     95f,  17f, 10f, 3f),
                ("C3_Berry2Vault",     105f,  18f, 11f, 2f),
                ("C3_HighWallArch",    116f,  16f, 5f,  4f),

                // Phần 4 (120..160)
                ("C4_Slope1Vault",     121f,  18f, 7f,  2f),
                ("C4_Slope2Vault",     128f,  17f, 7f,  3f),
                ("C4_SpikeCeiling",    135f,  16f, 10f, 4f),
                ("C4_DeathPitVault",   145f,  18f, 10f, 2f),
                ("C4_DividerArch",     155f,  16f, 5f,  4f),

                // Phần 5 (160..200)
                ("C5_PrePitVault",     160f,  18f, 9f,  2f),
                ("C5_FirePitArch",     169f,  17f, 7f,  3f),
                ("C5_PendulumMount",   176f,  17f, 10f, 3f),
                ("C5_AltarVault",      186f,  18f, 8f,  2f),
                ("C5_SanctumBackArch", 194f,  15f, 6f,  5f)
            };

            foreach (var seg in ceilingSegments)
            {
                CreateStoneRect(seg.name, seg.x, seg.yBottom, seg.w, seg.h, ceilingGroup.transform, addInnerBricks: true);
            }

            // =========================================================================
            // B. TRỤ THÉP (STEEL PILLARS), KHỐI THÉP 2x2 & DẦM THÉP TRANG TRÍ
            // =========================================================================
            CreateSteelPillar("P1_EntranceSteelPillar", 0f, 4f, 13f, pillarsGroup.transform, withCollider: true);
            CreateSteelBlock2x2("P1_EntranceSteelCap", 0f, 15f, pillarsGroup.transform);

            CreateSteelBlock2x2("P1_P2_ArchSteelBlock", 36f, 14f, pillarsGroup.transform, withCollider: true);
            CreateSteelBlock2x2("P2_P3_ArchSteelBlock", 76f, 14f, pillarsGroup.transform, withCollider: true);

            // Trụ thép đỡ Cối xay gió ngang ở đầu Phần 4 (X = 119..120, Y = 8..12, cắt 2 tiles phía trên để chừa lối nhảy qua Y = 12..14)
            CreateSteelPillar("P4_WindTunnelPillar", 119f, 8f, 4f, pillarsGroup.transform, withCollider: false);
            CreateSteelBlock2x2("P4_WindTunnelCap", 118f, 14f, pillarsGroup.transform, withCollider: true);

            CreateSteelBlock2x2("P4_P5_ArchSteelBlock", 156f, 14f, pillarsGroup.transform, withCollider: true);

            // Trụ thép hậu cảnh khóa cuối Điện Thờ Cổng Thần (X = 199..200, Y = 4..15)
            CreateSteelPillar("P5_EndSanctumPillar", 199f, 4f, 11f, pillarsGroup.transform, withCollider: true);
            CreateSteelBlock2x2("P5_EndSanctumCap", 198f, 13f, pillarsGroup.transform);

            // =========================================================================
            // C. ĐỊA HÌNH SÀN ĐÁ HẦM MỘ & CÁC HỐC LÒ NUNG (GROUND PLATFORMS)
            // =========================================================================

            // --- PHẦN 1: KHỞI ĐẦU (0..40) ---
            // 1. Thềm xuất phát (X: 0..8, Y: 0..4) + Dầm thép viền mặt trên
            CreateStoneRect("P1_StartLedge", 0f, 0f, 8f, 4f, groundGroup.transform, addInnerBricks: true);
            CreateSteelBeam("P1_StartSteelTrim", 1f, 3f, 6f, pillarsGroup.transform, withCollider: false, sortingOrder: 2);

            // 2. Cụm đá Hốc Vạc Lửa Đôi (X: 14..24): Gờ trái (14..18, Y: 0..4), Đáy hốc (18..20, Y: 0..3), Gờ phải (20..24, Y: 0..4)
            CreateStoneRect("P1_FireAlcove_Left", 14f, 0f, 4f, 4f, groundGroup.transform, addInnerBricks: true);
            CreateStoneRect("P1_FireAlcove_Bed",  18f, 0f, 2f, 3f, groundGroup.transform, addInnerBricks: false);
            CreateStoneRect("P1_FireAlcove_Right",20f, 0f, 4f, 4f, groundGroup.transform, addInnerBricks: true);

            // 3. Đáy Hố Chông #1 (X: 33..37, Y: 0..1)
            CreateStoneRect("P1_SpikePit1_Bottom", 33f, 0f, 4f, 1f, groundGroup.transform, addInnerBricks: false);

            // 4. Bệ mỏng One-Way vàng kim treo dây xích đỡ Dâu Tây #1 (X: 27..32, đỉnh Y = 11.8)
            CreateSuspendedOneWayBar("P1_OneWay_Berry1", 27f, 11.8f, 5f, gold: true, ceilingY: 18f, groundGroup.transform, propsGroup.transform);

            // --- PHẦN 2: KIWI #1 & ĐỆM LÒ XO (40..80) ---
            // 5. Đài Tế Lửa Kiwi #1 (X: 48..56): Gờ trái (48..50, Y: 0..4), Đáy hốc 4 Vạc Lửa (50..54, Y: 0..3), Gờ phải (54..56, Y: 0..4)
            CreateStoneRect("P2_Kiwi1Altar_Left", 48f, 0f, 2f, 4f, groundGroup.transform, addInnerBricks: false);
            CreateStoneRect("P2_Kiwi1Altar_Bed",  50f, 0f, 4f, 3f, groundGroup.transform, addInnerBricks: false);
            CreateStoneRect("P2_Kiwi1Altar_Right",54f, 0f, 2f, 4f, groundGroup.transform, addInnerBricks: false);

            // Thanh bệ treo xích sắt phía trên Kiwi #1 (X: 50..54, đỉnh Y = 10.5)
            CreateSuspendedOneWayBar("P2_OneWay_AboveKiwi1", 50f, 10.5f, 4f, gold: false, ceilingY: 18f, groundGroup.transform, propsGroup.transform);

            // 6. Đáy Hố Chông Sâu #2 (X: 56..60, Y: 0..1)
            CreateStoneRect("P2_SpikePit2_Bottom", 56f, 0f, 4f, 1f, groundGroup.transform, addInnerBricks: false);

            // 7. Thềm đá đặt Đệm lò xo Trampoline (X: 68..73, Y: 0..4)
            CreateStoneRect("P2_TrampolineLedge", 68f, 0f, 5f, 4f, groundGroup.transform, addInnerBricks: true);

            // 8. Vách đá cao nối Phần 2 sang Phần 3 (X: 73..82, Y: 0..6)
            CreateStoneRect("P2_P3_StepUpWall", 73f, 0f, 9f, 6f, groundGroup.transform, addInnerBricks: true);

            // --- PHẦN 3: HỒ LỬA NGẦM & KIWI #2 (80..120) ---
            // 9. Đáy Hồ Lửa Ngầm (X: 82..118, Y: 0..1)
            CreateStoneRect("P3_LavaLakeFloor", 82f, 0f, 36f, 1f, groundGroup.transform, addInnerBricks: false);

            // 10. Trụ đá giữa Hồ Lửa Ngầm (X: 96..101, Y: 1..5, đỡ mũ băng ở Y: 5..6)
            CreateStoneRect("P3_CenterPillarBase", 96f, 1f, 5f, 4f, groundGroup.transform, addInnerBricks: true);

            // 11. Vách núi cao đón người chơi lên đỉnh Thác Băng Phần 4 (X: 118..122, Y: 0..8)
            CreateStoneRect("P3_P4_HighCliffWall", 118f, 0f, 4f, 8f, groundGroup.transform, addInnerBricks: true);

            // --- PHẦN 4: THÁC BĂNG GIẬT CẤP 3 BẬC & HỐ TỬ THẦN (120..160) ---
            // 12. Chân đá đỡ Bậc Băng 1 (X: 122..129, Y: 0..5)
            CreateStoneRect("P4_Step1_StoneBase", 122f, 0f, 7f, 5f, groundGroup.transform, addInnerBricks: true);

            // 13. Chân đá đỡ Bậc Băng 2 (X: 129..136, Y: 0..3)
            CreateStoneRect("P4_Step2_StoneBase", 129f, 0f, 7f, 3f, groundGroup.transform, addInnerBricks: true);

            // 14. Chân đá đỡ Bậc Băng 3 (X: 136..142, Y: 0..1) + Trụ Đá Mỏ Neo Co-op trước Hố Tử Thần (X: 142..145, Y: 0..4)
            CreateStoneRect("P4_Step3_StoneBase", 136f, 0f, 6f, 1f, groundGroup.transform, addInnerBricks: false);
            CreateStoneRect("P4_CoopAnchorLedge", 142f, 0f, 3f, 4f, groundGroup.transform, addInnerBricks: true);

            // 15. Đáy Hố Tử Thần Vĩnh Viễn (X: 145..148, Y: 0..1, rộng đúng 3 tiles = 48px)
            CreateStoneRect("P4_DeathPitFloor", 145f, 0f, 3f, 1f, groundGroup.transform, addInnerBricks: false);

            // 16. Trụ đá ngăn cách cuối Phần 4 (X: 156..158, Y: 0..4)
            CreateStoneRect("P4_DividerLedge", 156f, 0f, 2f, 4f, groundGroup.transform, addInnerBricks: false);

            // --- PHẦN 5: VỀ ĐÍCH - HÀNH LANG CON LẮC & ĐIỆN THỜ CỔNG THẦN (160..200) ---
            // 17. Đáy Vực Lửa Cuối (X: 168..175, Y: 0..1)
            CreateStoneRect("P5_FinalFirePitFloor", 168f, 0f, 7f, 1f, groundGroup.transform, addInnerBricks: false);

            // 18. Thềm Điện Thờ Đích (X: 187..200, Y: 0..4) + Bục Thép Tế Lễ (X: 190..198, Y: 4..5)
            CreateStoneRect("P5_VictoryAltarPlatform", 187f, 0f, 13f, 4f, groundGroup.transform, addInnerBricks: true);
            CreateSteelBeam("P5_AltarRaisedDais", 190f, 4f, 8f, pillarsGroup.transform, withCollider: true, sortingOrder: 2);

            // 19. Thùng gỗ trang trí (Boxes) tạo điểm nhấn thị giác
            Sprite box1Sprite = LoadFirstSprite(Box1Path, "Idle_0");
            Sprite box3Sprite = LoadFirstSprite(Box3Path, "Idle_0");
            if (box1Sprite != null)
            {
                CreateDecoProp("P1_DecoCrate_Box1", new Vector3(15.4f, 4.75f, 0f), box1Sprite, propsGroup.transform, sortingOrder: 2);
            }
            if (box3Sprite != null)
            {
                CreateDecoProp("P2_DecoCrate_Box3", new Vector3(75.1f, 6.75f, 0f), box3Sprite, propsGroup.transform, sortingOrder: 2);
            }
        }

        private static GameObject CreateStoneRect(string name, float xLeft, float yBottom, float width, float height, Transform parent, bool addInnerBricks)
        {
            Vector2 center = new Vector2(xLeft + width * 0.5f, yBottom + height * 0.5f);
            Vector2 size = new Vector2(width, height);

            GameObject boxGo = new GameObject(name);
            boxGo.transform.SetParent(parent);
            boxGo.transform.position = new Vector3(center.x, center.y, 0f);

            int groundLayer = LayerMask.NameToLayer("Ground");
            if (groundLayer >= 0) boxGo.layer = groundLayer;

            SpriteRenderer sr = boxGo.AddComponent<SpriteRenderer>();
            sr.sprite = stoneBlockSprite;
            sr.drawMode = SpriteDrawMode.Sliced;
            sr.tileMode = SpriteTileMode.Continuous;
            sr.size = size;
            sr.sortingOrder = 1;

            BoxCollider2D col = boxGo.AddComponent<BoxCollider2D>();
            col.size = size;
            col.offset = Vector2.zero;

            // Điểm xuyết các cụm gạch đá lẻ (32x32 = 2x2 units) bên trong lòng khối đá lớn
            if (addInnerBricks && stoneInnerBrickSprite != null && width >= 3f && height >= 3f)
            {
                int wInt = Mathf.RoundToInt(width);
                int hInt = Mathf.RoundToInt(height);
                for (int r = 1; r < hInt - 1; r += 2)
                {
                    for (int c = 1; c < wInt - 1; c += 3)
                    {
                        int offsetC = c + ((r / 2) % 2);
                        if (offsetC + 2 <= wInt - 1 && r + 2 <= hInt - 1)
                        {
                            GameObject brickChild = new GameObject($"InnerBrick_{r}_{offsetC}");
                            brickChild.transform.SetParent(boxGo.transform, false);
                            float localX = -width * 0.5f + offsetC + 1.0f;
                            float localY = height * 0.5f - r - 1.0f;
                            brickChild.transform.localPosition = new Vector3(localX, localY, 0f);

                            SpriteRenderer bsr = brickChild.AddComponent<SpriteRenderer>();
                            bsr.sprite = stoneInnerBrickSprite;
                            bsr.sortingOrder = 2;
                        }
                    }
                }
            }

            return boxGo;
        }

        private static void CreateSteelPillar(string name, float xLeft, float yBottom, float height, Transform parent, bool withCollider)
        {
            if (steelPillarVertSprite == null) return;
            GameObject go = new GameObject(name);
            go.transform.SetParent(parent);
            go.transform.position = new Vector3(xLeft + 0.5f, yBottom + height * 0.5f, 0f);

            int groundLayer = LayerMask.NameToLayer("Ground");
            if (groundLayer >= 0) go.layer = groundLayer;

            SpriteRenderer sr = go.AddComponent<SpriteRenderer>();
            sr.sprite = steelPillarVertSprite;
            sr.drawMode = SpriteDrawMode.Sliced;
            sr.tileMode = SpriteTileMode.Continuous;
            sr.size = new Vector2(1f, height);
            sr.sortingOrder = 0;

            if (withCollider)
            {
                BoxCollider2D col = go.AddComponent<BoxCollider2D>();
                col.size = new Vector2(1f, height);
            }
        }

        private static void CreateSteelBeam(string name, float xLeft, float yBottom, float width, Transform parent, bool withCollider, int sortingOrder = 2)
        {
            if (steelBeamHorizSprite == null) return;
            GameObject go = new GameObject(name);
            go.transform.SetParent(parent);
            go.transform.position = new Vector3(xLeft + width * 0.5f, yBottom + 0.5f, 0f);

            int groundLayer = LayerMask.NameToLayer("Ground");
            if (groundLayer >= 0) go.layer = groundLayer;

            SpriteRenderer sr = go.AddComponent<SpriteRenderer>();
            sr.sprite = steelBeamHorizSprite;
            sr.drawMode = SpriteDrawMode.Sliced;
            sr.tileMode = SpriteTileMode.Continuous;
            sr.size = new Vector2(width, 1f);
            sr.sortingOrder = sortingOrder;

            if (withCollider)
            {
                BoxCollider2D col = go.AddComponent<BoxCollider2D>();
                col.size = new Vector2(width, 1f);
            }
        }

        private static void CreateSteelBlock2x2(string name, float xLeft, float yBottom, Transform parent, bool withCollider = false)
        {
            if (steelBlock2x2Sprite == null) return;
            GameObject go = new GameObject(name);
            go.transform.SetParent(parent);
            go.transform.position = new Vector3(xLeft + 1.0f, yBottom + 1.0f, 0f);

            int groundLayer = LayerMask.NameToLayer("Ground");
            if (groundLayer >= 0) go.layer = groundLayer;

            SpriteRenderer sr = go.AddComponent<SpriteRenderer>();
            sr.sprite = steelBlock2x2Sprite;
            sr.sortingOrder = 2;

            if (withCollider)
            {
                BoxCollider2D col = go.AddComponent<BoxCollider2D>();
                col.size = new Vector2(2f, 2f);
            }
        }

        private static void CreateSuspendedOneWayBar(string name, float xLeft, float yTop, float width, bool gold, float ceilingY, Transform platformParent, Transform chainParent)
        {
            Sprite barSprite = gold ? oneWayGoldSprite : oneWayGreySprite;
            if (barSprite == null) return;

            GameObject platGo = new GameObject(name);
            platGo.transform.SetParent(platformParent);
            platGo.transform.position = new Vector3(xLeft + width * 0.5f, yTop - 0.25f, 0f);

            int groundLayer = LayerMask.NameToLayer("Ground");
            if (groundLayer >= 0) platGo.layer = groundLayer;

            SpriteRenderer sr = platGo.AddComponent<SpriteRenderer>();
            sr.sprite = barSprite;
            sr.drawMode = SpriteDrawMode.Sliced;
            sr.tileMode = SpriteTileMode.Continuous;
            sr.size = new Vector2(width, 0.5f);
            sr.sortingOrder = 2;

            BoxCollider2D col = platGo.AddComponent<BoxCollider2D>();
            col.size = new Vector2(width, 0.5f);
            col.usedByEffector = true;

            PlatformEffector2D effector = platGo.AddComponent<PlatformEffector2D>();
            effector.useOneWay = true;
            effector.useOneWayGrouping = true;
            effector.surfaceArc = 180f;

            // Tạo 2 sợi dây xích treo từ trần xuống thanh bệ
            Sprite chainSprite = LoadFirstSprite(PlatformChainPath, "Chain_0");
            if (chainSprite != null)
            {
                GameObject chainGroup = new GameObject($"{name}_Chains");
                chainGroup.transform.SetParent(chainParent);
                float[] chainXs = { xLeft + 0.5f, xLeft + width - 0.5f };
                foreach (float cx in chainXs)
                {
                    for (float cy = yTop + 0.25f; cy < ceilingY; cy += 0.5f)
                    {
                        GameObject link = new GameObject("ChainLink");
                        link.transform.SetParent(chainGroup.transform);
                        link.transform.position = new Vector3(cx, cy, 0f);
                        SpriteRenderer lsr = link.AddComponent<SpriteRenderer>();
                        lsr.sprite = chainSprite;
                        lsr.sortingOrder = 0;
                    }
                }
            }
        }

        private static void CreateDecoProp(string name, Vector3 pos, Sprite sprite, Transform parent, int sortingOrder)
        {
            GameObject go = new GameObject(name);
            go.transform.SetParent(parent);
            go.transform.position = pos;
            SpriteRenderer sr = go.AddComponent<SpriteRenderer>();
            sr.sprite = sprite;
            sr.sortingOrder = sortingOrder;
        }

        #endregion

        #region Ice Blocks (Sử dụng trực tiếp IceRoad.prefab chính thức với Sprite 9-Slice 48x48)

        private static void BuildAllIceBlocks(Transform parent)
        {
            // Phần 1: Khởi đầu
            InstantiateIceRoadRect(parent, "P1_IceRoad_Intro",        8f,  0f, 6f,  4f);
            InstantiateIceRoadRect(parent, "P1_IceRoad_ToSpikePit",  24f,  0f, 9f,  4f);

            // Phần 2: Đà trượt băng nối Phần 1 -> Phần 2 & Sàn băng đáp sau hố gai
            InstantiateIceRoadRect(parent, "P2_IceRoad_Runup",       37f,  0f, 11f, 4f);
            InstantiateIceRoadRect(parent, "P2_IceRoad_Landing",     60f,  0f, 8f,  4f);

            // Phần 3: Mũ băng trên đỉnh cột trụ giữa Hồ Lửa Ngầm
            InstantiateIceRoadRect(parent, "P3_IceRoad_CenterPillar",96f,  5f, 5f,  1f);

            // Phần 4: Thác băng giật cấp 3 bậc & Sàn băng sau Hố Tử Thần
            InstantiateIceRoadRect(parent, "P4_IceRoad_Slope1",     122f,  5f, 7f,  3f);
            InstantiateIceRoadRect(parent, "P4_IceRoad_Slope2",     129f,  3f, 7f,  3f);
            InstantiateIceRoadRect(parent, "P4_IceRoad_Slope3",     136f,  1f, 6f,  3f);
            InstantiateIceRoadRect(parent, "P4_IceRoad_AfterPit",   148f,  0f, 8f,  4f);

            // Phần 5: Thềm băng trước vực lửa cuối & Hành lang băng dưới Cầu Gai Con Lắc
            InstantiateIceRoadRect(parent, "P5_IceRoad_PrePit",     158f,  0f, 10f, 4f);
            InstantiateIceRoadRect(parent, "P5_IceRoad_Pendulum",   175f,  0f, 12f, 4f);
        }

        private static void InstantiateIceRoadRect(Transform parent, string name, float xLeft, float yBottom, float width, float height)
        {
            GameObject prefab = LoadPrefab("IceRoad");
            if (prefab == null) return;

            Vector2 center = new Vector2(xLeft + width * 0.5f, yBottom + height * 0.5f);
            Vector2 size = new Vector2(width, height);

            GameObject inst = (GameObject)PrefabUtility.InstantiatePrefab(prefab, parent);
            inst.name = name;
            inst.transform.position = new Vector3(center.x, center.y, 0f);

            SpriteRenderer sr = inst.GetComponent<SpriteRenderer>();
            if (sr != null)
            {
                if (iceBlock9SliceSprite != null) sr.sprite = iceBlock9SliceSprite;
                sr.drawMode = SpriteDrawMode.Sliced;
                sr.tileMode = SpriteTileMode.Continuous;
                sr.size = size;
                sr.sortingOrder = 3;
            }

            inst.transform.localScale = Vector3.one;

            foreach (BoxCollider2D col in inst.GetComponents<BoxCollider2D>())
            {
                if (col.isTrigger)
                {
                    col.size = new Vector2(size.x, size.y + 0.2f);
                    col.offset = new Vector2(0f, 0.1f);
                }
                else
                {
                    col.size = size;
                    col.offset = Vector2.zero;
                }
            }

            ParticleSystem dust = inst.GetComponentInChildren<ParticleSystem>();
            if (dust != null)
            {
                dust.transform.localPosition = new Vector3(0f, size.y * 0.5f, 0f);
                ParticleSystem.ShapeModule shape = dust.shape;
                shape.scale = new Vector3(size.x, 0.1f, 0.1f);
            }
        }

        #endregion

        #region Module 3 Gadgets (Trampoline, FallingPlatform, Fan, DeathPit, Arrow)

        private static void BuildModule3Gadgets(Transform parent)
        {
            // 1. ĐỆM LÒ XO TRAMPOLINE (Phần 2: X = 70.5, Y = 4.0 khớp mặt trên P2_TrampolineLedge, bật lên vách Y = 6)
            GameObject trampGo = InstantiatePrefab("Trampoline", parent);
            if (trampGo != null)
            {
                trampGo.name = "P2_Trampoline_To_P3";
                trampGo.transform.position = new Vector3(70.5f, 4.0f, 0f);
            }

            // 2. BỆ ĐÁ SỤP FALLING PLATFORM (Phần 1: 2 bệ lên Dâu Tây #1; Phần 3: 1 bệ tự hồi sau 3s dưới Dâu Tây #2)
            GameObject fp1 = InstantiatePrefab("FallingPlatform", parent);
            if (fp1 != null)
            {
                fp1.name = "P1_FallingPlatform_1";
                fp1.transform.position = new Vector3(18.0f, 7.8f, 0f);
            }

            GameObject fp2 = InstantiatePrefab("FallingPlatform", parent);
            if (fp2 != null)
            {
                fp2.name = "P1_FallingPlatform_2";
                fp2.transform.position = new Vector3(23.0f, 10.0f, 0f);
            }

            GameObject fp3 = InstantiatePrefab("FallingPlatform", parent);
            if (fp3 != null)
            {
                fp3.name = "P3_FallingPlatform_Berry2";
                fp3.transform.position = new Vector3(114.0f, 10.0f, 0f);

                // Cho phép tự hồi sau respawnDuration (3s) để người chơi lỡ hụt dâu hoặc chơi 2P vẫn quay lại lấy được
                FallingPlatform fp3Comp = fp3.GetComponent<FallingPlatform>();
                if (fp3Comp != null)
                {
                    SerializedObject so = new SerializedObject(fp3Comp);
                    so.FindProperty("isPermanentInRun").boolValue = false;
                    so.ApplyModifiedProperties();
                }
            }

            // 3. CỐI XAY GIÓ NGANG FANTRAP (Phần 4: cặp quạt gắn trên trụ thép X = 120.3, Y = 9.5 & 11.0 thổi sang phải)
            CreateHorizontalFan(parent, "P4_FanTrap_Horizontal_Lower", new Vector3(120.3f, 9.5f, 0f));
            CreateHorizontalFan(parent, "P4_FanTrap_Horizontal_Upper", new Vector3(120.3f, 11.0f, 0f));

            // 4. HỐ TỬ THẦN VĨNH VIỄN DEATHPIT (Phần 4: X = 145..148, Y = 3.3125, rộng đúng 3 tiles = 48px)
            GameObject dp1 = InstantiatePrefab("DeathPit", parent);
            if (dp1 != null)
            {
                dp1.name = "P4_DeathPit_Block1";
                dp1.transform.position = new Vector3(145.75f, 3.3125f, 0f);
            }

            GameObject dp2 = InstantiatePrefab("DeathPit", parent);
            if (dp2 != null)
            {
                dp2.name = "P4_DeathPit_Block2";
                dp2.transform.position = new Vector3(147.25f, 3.3125f, 0f);

                // Scene chuẩn lưu override m_FlipY = 0 cho SpriteRenderer của khối này dù giá trị
                // trùng mặc định của prefab. Ghi tường minh để lần Build sau cho ra kết quả khớp.
                SpriteRenderer dp2Sr = dp2.GetComponent<SpriteRenderer>();
                if (dp2Sr != null)
                {
                    dp2Sr.flipY = false;
                    PrefabUtility.RecordPrefabInstancePropertyModifications(dp2Sr);
                    EditorUtility.SetDirty(dp2Sr);
                }
            }

            // 5. MŨI TÊN ĐẨY KHÍ ARROWBOOSTER:
            // Phần 3: Treo lơ lửng tại X = 109.5, Y = 7.5 phóng lên Dâu Tây #2
            GameObject ab1 = InstantiatePrefab("ArrowBooster", parent);
            if (ab1 != null)
            {
                ab1.name = "P3_ArrowBooster_To_Berry2";
                ab1.transform.position = new Vector3(109.5f, 7.5f, 0f);
                SetupArrowBooster(ab1, new Vector2(1f, 0.85f).normalized, 14f);
            }

            // Phần 5: Phóng vượt vực lửa cuối (X = 171.5, Y = 6.2)
            GameObject ab2 = InstantiatePrefab("ArrowBooster", parent);
            if (ab2 != null)
            {
                ab2.name = "P5_ArrowBooster_FinalPit";
                ab2.transform.position = new Vector3(171.5f, 6.2f, 0f);
                SetupArrowBooster(ab2, new Vector2(1f, 0.7f).normalized, 14f);
            }
        }

        private static void CreateHorizontalFan(Transform parent, string name, Vector3 pos)
        {
            GameObject fanGo = InstantiatePrefab("FanTrap", parent);
            if (fanGo == null) return;

            fanGo.name = name;
            fanGo.transform.position = pos;
            fanGo.transform.rotation = Quaternion.Euler(0f, 0f, -90f); // Xoay mặt quạt hướng sang phải

            FanTrap ft = fanGo.GetComponent<FanTrap>();
            if (ft != null)
            {
                SerializedObject so = new SerializedObject(ft);
                so.FindProperty("windDirection").vector2Value = Vector2.right;
                so.FindProperty("windForce").floatValue = 15f;
                so.FindProperty("isActive").boolValue = true;
                so.ApplyModifiedProperties();

                Transform wz = fanGo.transform.Find("WindZone");
                if (wz != null)
                {
                    BoxCollider2D wzCol = wz.GetComponent<BoxCollider2D>();
                    if (wzCol != null)
                    {
                        wzCol.size = new Vector2(2.0f, 12.0f);
                        wzCol.offset = new Vector2(0f, 6.25f);
                    }
                }
            }
        }

        private static void SetupArrowBooster(GameObject abGo, Vector2 dir, float force)
        {
            float angle = Mathf.Atan2(dir.y, dir.x) * Mathf.Rad2Deg - 90f;
            abGo.transform.rotation = Quaternion.Euler(0f, 0f, angle);

            ArrowBooster ab = abGo.GetComponent<ArrowBooster>();
            if (ab != null)
            {
                SerializedObject so = new SerializedObject(ab);
                so.FindProperty("boostDirection").vector2Value = dir;
                so.FindProperty("boostForce").floatValue = force;
                so.FindProperty("reactivateDelay").floatValue = 2.5f;
                so.ApplyModifiedProperties();
            }
        }

        #endregion

        #region Traps & Hazards (Vạc Lửa, Chông Gai, Cầu Gai Con Lắc)

        private static void BuildTrapsAndHazards(Transform parent)
        {
            Sprite spikesSprite = LoadFirstSprite(SpikesTexturePath, "Idle_0");

            // 1. CHÔNG GAI TRẦN (Gắn sát đáy các vòm trần đá):
            CreateSpikeRowFromLeft("P1_CeilingSpikes",      16f, 16.5f, 8, parent, spikesSprite, pointingDown: true);
            CreateSpikeRowFromLeft("P1_P2_ArchSpikes",      36f, 13.5f, 2, parent, spikesSprite, pointingDown: true);
            CreateSpikeRowFromLeft("P2_CeilingSpikes",      56f, 16.5f, 6, parent, spikesSprite, pointingDown: true);
            CreateSpikeRowFromLeft("P3_CeilingSpikes",      96f, 16.5f, 8, parent, spikesSprite, pointingDown: true);
            CreateSpikeRowFromLeft("P4_CeilingSpikes",     136f, 15.5f, 8, parent, spikesSprite, pointingDown: true);
            CreateSpikeRowFromLeft("P5_CeilingSpikes",     177f, 16.5f, 8, parent, spikesSprite, pointingDown: true);

            // 2. CHÔNG GAI ĐÁY HỐ SÀN & TRÊN NỬA PHẢI 3 KHỐI BĂNG PHẦN 4 (đã bỏ Spike_0 đầu mỗi phiến băng, còn Spike_1 & Spike_2):
            CreateSpikeRowFromLeft("P1_FloorSpikes_Pit1",   33f,  1.5f, 4, parent, spikesSprite, pointingDown: false);
            CreateSpikeRowFromLeft("P2_FloorSpikes_Pit2",   56f,  1.5f, 4, parent, spikesSprite, pointingDown: false);
            CreateSpikeRowFromLeft("P4_IceSlope1_Spikes", 125.5f, 8.5f, 3, parent, spikesSprite, pointingDown: false, customWidth: 3.5f, skipFirstSpike: true);
            CreateSpikeRowFromLeft("P4_IceSlope2_Spikes", 132.5f, 6.5f, 3, parent, spikesSprite, pointingDown: false, customWidth: 3.5f, skipFirstSpike: true);
            CreateSpikeRowFromLeft("P4_IceSlope3_Spikes", 139.0f, 4.5f, 3, parent, spikesSprite, pointingDown: false, customWidth: 3.0f, skipFirstSpike: true);

            // 3. VẠC LỬA CHU KỲ (2s tắt - 0.35s báo - 1s bật, đặt âm trong hốc đá sao cho mặt vạc khớp mặt sàn):
            // Phần 1: Hốc 2 Vạc Lửa (X = 18.5 & 19.5, tâm Y = 4.0 -> đế vạc nằm ở Y = 3..4, ngọn lửa ở Y = 4..5)
            CreateFireTrap(parent, "P1_FireTrap_0", new Vector3(18.5f, 4.0f, 0f));
            CreateFireTrap(parent, "P1_FireTrap_1", new Vector3(19.5f, 4.0f, 0f));

            // Phần 2: Đài Tế Lửa 4 Vạc dưới Kiwi #1 (X = 50.5, 51.5, 52.5, 53.5 tại Y = 4.0)
            for (int i = 0; i < 4; i++)
            {
                CreateFireTrap(parent, $"P2_FireTrap_Kiwi1_{i}", new Vector3(50.5f + i * 1.0f, 4.0f, 0f));
            }

            // Phần 3: Hồ Lửa Ngầm Liên Hoàn ở 2 lòng hồ (Trái: X = 82..96, Phải: X = 101..118, tâm Y = 2.0 trên đáy Y = 1.0)
            for (int fx = 82; fx < 96; fx++)
            {
                CreateFireTrap(parent, $"P3_LavaFire_Left_{fx}", new Vector3(fx + 0.5f, 2.0f, 0f));
            }
            for (int fx = 101; fx < 118; fx++)
            {
                CreateFireTrap(parent, $"P3_LavaFire_Right_{fx}", new Vector3(fx + 0.5f, 2.0f, 0f));
            }

            // Phần 4: 3 Vạc lửa đáy Hố Tử Thần Vĩnh Viễn (X = 145.5, 146.5, 147.5 tại Y = 2.0)
            for (int i = 0; i < 3; i++)
            {
                CreateFireTrap(parent, $"P4_DeathPitFire_{i}", new Vector3(145.5f + i * 1.0f, 2.0f, 0f));
            }

            // Phần 5: 7 Vạc lửa Vực Cuối (X = 168.5..174.5 tại Y = 2.0)
            for (int i = 0; i < 7; i++)
            {
                CreateFireTrap(parent, $"P5_FinalPitFire_{i}", new Vector3(168.5f + i * 1.0f, 2.0f, 0f));
            }

            // 4. CẦU GAI CON LẮC XÍCH SẮT (Phần 5: treo từ vòm trần X = 181.0, Y = 16.8 xuống Y = 7.0)
            CreateSpikedBallPendulum(parent, new Vector3(181.0f, 16.8f, 0f), length: 9.8f);
        }

        private static void CreateSpikeRowFromLeft(string name, float xLeft, float yCenter, int count, Transform parent, Sprite sprite, bool pointingDown, float customWidth = -1f, bool skipFirstSpike = false)
        {
            float totalWidth = customWidth > 0f ? customWidth : count * 1.0f;
            GameObject row = new GameObject(name);
            row.transform.SetParent(parent);
            row.transform.position = new Vector3(xLeft + totalWidth * 0.5f, yCenter, 0f);
            row.transform.localScale = new Vector3(totalWidth / count, 1f, 1f);

            int trapsLayer = LayerMask.NameToLayer("Traps");
            if (trapsLayer >= 0) row.layer = trapsLayer;
            row.tag = "Hazard";

            float startX = -((count - 1) * 0.5f);
            int firstIndex = skipFirstSpike ? 1 : 0;
            for (int i = firstIndex; i < count; i++)
            {
                GameObject sGo = new GameObject($"Spike_{i}");
                sGo.transform.SetParent(row.transform, false);
                sGo.transform.localScale = Vector3.one;
                sGo.transform.localPosition = new Vector3(startX + i * 1.0f, 0f, 0f);
                if (pointingDown)
                {
                    sGo.transform.localRotation = Quaternion.Euler(180f, 0f, 0f);
                }

                SpriteRenderer sr = sGo.AddComponent<SpriteRenderer>();
                sr.sprite = sprite;
                sr.sortingOrder = 5;
            }

            int activeCount = count - firstIndex;
            float offsetX = skipFirstSpike ? 0.5f : 0f;
            BoxCollider2D col = row.AddComponent<BoxCollider2D>();
            col.isTrigger = true;
            col.size = new Vector2(activeCount * 1.0f, 0.55f);
            col.offset = new Vector2(offsetX, pointingDown ? 0.15f : -0.15f);
        }

        private static void CreateFireTrap(Transform parent, string name, Vector3 pos)
        {
            // Prefab chuẩn đã tự cấu hình cooldown/warning/active, hitbox và đế Ground.
            GameObject fireGo = InstantiatePrefab("FireTrap", parent);
            if (fireGo == null)
            {
                Debug.LogError($"[Level03SceneBuilder] Thiếu prefab FireTrap — không tạo được '{name}'.");
                return;
            }

            fireGo.name = name;
            fireGo.transform.position = pos;

            // Prefab gốc dùng sortingOrder 0; Scene Màn 3 cần 6 để nằm trên nền.
            SpriteRenderer sr = fireGo.GetComponentInChildren<SpriteRenderer>(true);
            if (sr != null) sr.sortingOrder = 6;
        }

        private static void CreateSpikedBallPendulum(Transform parent, Vector3 pivotPos, float length)
        {
            // Prefab chuẩn đã có pivot, ball hazard, xích và collider. Chỉ đặt vị trí treo + độ dài tay đòn.
            GameObject pendulumGo = InstantiatePrefab("SpikedBall", parent);
            if (pendulumGo == null)
            {
                Debug.LogError("[Level03SceneBuilder] Thiếu prefab SpikedBall — không tạo được Cầu Gai Con Lắc.");
                return;
            }

            pendulumGo.name = "P5_SpikedBallPendulum";
            pendulumGo.transform.position = pivotPos;

            SpikedBallPendulum pendulum = pendulumGo.GetComponent<SpikedBallPendulum>();
            if (pendulum != null)
            {
                SerializedObject so = new SerializedObject(pendulum);
                SerializedProperty armProp = so.FindProperty("armLength");
                if (armProp != null && !Mathf.Approximately(armProp.floatValue, length))
                {
                    armProp.floatValue = length;
                    so.ApplyModifiedPropertiesWithoutUndo();
                }
            }
        }

        #endregion

        #region Relics & Goal (Bệ Nâng kèm Ray Xích, Kiwi [3/3], Dâu Tây, Đích)

        private static void BuildRelicsAndGoal(Transform parent)
        {
            Sprite kiwiSprite = LoadFirstSprite(KiwiPath, "Kiwi_0");
            Sprite strawberrySprite = LoadFirstSprite(StrawberryPath, "Strawberry_0");
            Sprite chainSprite = LoadFirstSprite(PlatformChainPath, "Chain_0");

            // 1. BỆ XUẤT PHÁT LEVEL START ĐÃ ĐƯỢC TẠO BẰNG PREFAB 'LevelStart' TẠI ROOT (X = 2.2, Y = 4.0)

            // 2. 3 TRÁI KIWI CỔ VẬT BẮT BUỘC [3/3] ĐỂ MỞ CỔNG THẦN:
            CreateCollectible(parent, "Kiwi_Relic_1", new Vector3(52.0f, 6.6f, 0f), kiwiSprite, isRelic: true);
            CreateCollectible(parent, "Kiwi_Relic_2", new Vector3(104.5f, 11.8f, 0f), kiwiSprite, isRelic: true);
            CreateCollectible(parent, "Kiwi_Relic_3", new Vector3(148.2f, 5.3f, 0f), kiwiSprite, isRelic: true);

            // 3. 2 QUẢ THƯỞNG PHỤ: DÂU TÂY
            CreateCollectible(parent, "Berry_Bonus_1", new Vector3(29.5f, 13.0f, 0f), strawberrySprite, isRelic: false);
            CreateCollectible(parent, "Berry_Bonus_2", new Vector3(114.0f, 11.8f, 0f), strawberrySprite, isRelic: false);

            // 4. BỆ NÂNG DI ĐỘNG (MovingPlatform) KÈM ĐƯỜNG RAY MẮT XÍCH (Chain.png) KHỚP 100% ẢNH DEMO:
            // Bệ Nâng Ngang X ở Phần 3: Ray xích từ X = 84.75 -> 94.5 tại Y = 5.5; Bệ đặt tại (89.5, 5.5), tâm bệ đi hết 2 đầu ray xích (startOffset = -4.75, moveOffset = 9.75)
            CreateMovingPlatformWithChainTrack(
                parent,
                "P3_MovingPlatform_X",
                initialPos: new Vector3(89.5f, 5.5f, 0f),
                trackStart: new Vector3(84.75f, 5.5f, 0f),
                trackEnd: new Vector3(94.5f, 5.5f, 0f),
                startOffset: new Vector2(-4.75f, 0f),
                moveOffset: new Vector2(9.75f, 0f),
                speed: 3.5f,
                chainSprite: chainSprite);

            // Bệ Nâng Dọc Y ở Phần 3: Ray xích dọc tại X = 104.5 từ Y = 4.25 (dưới bệ) lên tới Y = 11.0 (dưới Kiwi #2); Bệ đặt tại (104.5, 6.8) đúng như ảnh demo
            CreateMovingPlatformWithChainTrack(
                parent,
                "P3_MovingPlatform_Y",
                initialPos: new Vector3(104.5f, 6.8f, 0f),
                trackStart: new Vector3(104.5f, 4.25f, 0f),
                trackEnd: new Vector3(104.5f, 11.0f, 0f),
                startOffset: new Vector2(0f, -2.55f),
                moveOffset: new Vector2(0f, 6.75f),
                speed: 3.0f,
                chainSprite: chainSprite);

            // 5. ĐIỆN THỜ CỔNG THẦN CUỐI MÀN (Đặt trên Bục Thép Tế Lễ Y = 5.0 -> tâm Y = 7.0 cho sprite 64x64)
            // ExitGate đặt ở root Scene (không nằm trong nhóm) đúng như Scene chuẩn.
            CreateVictoryAltar(new Vector3(194.0f, 6.46f, 0f));
        }

        private static void CreateCollectible(Transform parent, string name, Vector3 pos, Sprite sprite, bool isRelic)
        {
            // Prefab chuẩn tự mang SpriteRenderer + CircleCollider2D trigger + CollectibleItem đã cấu hình.
            string prefabName = isRelic ? "Fruit_Kiwi" : "Fruit_Strawberry";
            GameObject itemGo = InstantiatePrefab(prefabName, parent);
            if (itemGo == null)
            {
                Debug.LogError($"[Level03SceneBuilder] Thiếu prefab {prefabName} — không tạo được '{name}'.");
                return;
            }

            itemGo.name = name;
            itemGo.transform.position = pos;

            SpriteRenderer sr = itemGo.GetComponent<SpriteRenderer>();
            if (sr != null)
            {
                sr.sprite = sprite;
                sr.sortingOrder = 9;
            }
        }

        private static void CreateMovingPlatformWithChainTrack(
            Transform parent,
            string name,
            Vector3 initialPos,
            Vector3 trackStart,
            Vector3 trackEnd,
            Vector2 startOffset,
            Vector2 moveOffset,
            float speed,
            Sprite chainSprite)
        {
            // Vẽ đường ray mắt xích cố định nối giữa điểm đầu và điểm cuối với bước mắt xích chuẩn 0.75 unit (12px)
            if (chainSprite != null)
            {
                GameObject trackGo = new GameObject($"{name}_ChainTrack");
                trackGo.transform.SetParent(parent);
                float dist = Vector3.Distance(trackStart, trackEnd);
                int steps = Mathf.Max(2, Mathf.RoundToInt(dist / 0.75f));
                for (int i = 0; i <= steps; i++)
                {
                    float t = (float)i / steps;
                    Vector3 p = Vector3.Lerp(trackStart, trackEnd, t);
                    GameObject link = new GameObject($"TrackLink_{i}");
                    link.transform.SetParent(trackGo.transform);
                    link.transform.position = p;
                    SpriteRenderer lsr = link.AddComponent<SpriteRenderer>();
                    lsr.sprite = chainSprite;
                    lsr.sortingOrder = 1;
                }
            }

            GameObject platGo = InstantiatePrefab("MovingPlatform", parent);
            if (platGo == null)
            {
                Debug.LogError($"[Level03SceneBuilder] Thiếu prefab MovingPlatform — không tạo được '{name}'.");
                return;
            }

            platGo.name = name;
            platGo.transform.position = initialPos;

            MovingPlatform platform = platGo.GetComponent<MovingPlatform>();
            if (platform != null)
            {
                SerializedObject so = new SerializedObject(platform);
                SerializedProperty spStart = so.FindProperty("startOffset");
                SerializedProperty spMove = so.FindProperty("moveOffset");
                SerializedProperty spSpeed = so.FindProperty("speed");

                Vector2 oldStart = spStart.vector2Value;
                Vector2 oldMove = spMove.vector2Value;
                spStart.vector2Value = startOffset;
                spMove.vector2Value = moveOffset;
                spSpeed.floatValue = speed;
                so.ApplyModifiedPropertiesWithoutUndo();

                // Scene chuẩn lưu cả hai thành phần X/Y của startOffset và moveOffset kể cả khi
                // giá trị trùng mặc định của prefab. Unity chỉ ghi override cho thành phần thực sự
                // đổi giá trị, nên ép ghi bằng cách lệch rồi trả về đúng giá trị đích.
                ForceVector2ComponentOverride(platform, "startOffset", oldStart, startOffset);
                ForceVector2ComponentOverride(platform, "moveOffset", oldMove, moveOffset);
            }
        }

        private static void CreateVictoryAltar(Vector3 pos)
        {
            // Prefab chuẩn đã có SpriteRenderer + Animator + collider trigger + ExitGate.
            GameObject exitGateGo = InstantiatePrefab("ExitGate", null);
            if (exitGateGo == null)
            {
                Debug.LogError("[Level03SceneBuilder] Thiếu prefab ExitGate — không tạo được cổng kết thúc.");
                return;
            }

            exitGateGo.name = "ExitGate";
            exitGateGo.transform.position = pos;

            // Scene chuẩn (Level_03.unity) KHÔNG còn nhãn "StatusText" bên trong ExitGate, nhưng
            // vẫn giữ lại các override do nhãn đó từng tạo ra (statusLabel, font, material,
            // anchored position, cast/receive shadows). Dựng lại đúng chuỗi thao tác đó rồi mới gỡ
            // nhãn, để bản Build sau cho ra kết quả trùng khớp scene chuẩn.
            Transform statusLabelTf = exitGateGo.transform.Find("StatusText");
            if (statusLabelTf != null)
            {
                ApplyLegacyStatusLabelOverrides(exitGateGo, statusLabelTf);
                UnityEngine.Object.DestroyImmediate(statusLabelTf.gameObject);
            }

            ExitGate gate = exitGateGo.GetComponent<ExitGate>();
            if (gate != null)
            {
                SerializedObject gateSo = new SerializedObject(gate);
                SerializedProperty labelProp = gateSo.FindProperty("statusLabel");
                if (labelProp != null)
                {
                    labelProp.objectReferenceValue = null;
                    gateSo.ApplyModifiedPropertiesWithoutUndo();
                }
            }
        }

        /// <summary>
        /// Ghi lại đúng các override mà nhãn "StatusText" từng tạo ra trong scene chuẩn trước khi
        /// nhãn bị gỡ bỏ: font TMP, material, anchored position, cast/receive shadows và
        /// statusLabel = null trên ExitGate. Giá trị lấy nguyên từ scene chuẩn Level_03.unity.
        /// </summary>
        private static void ApplyLegacyStatusLabelOverrides(GameObject exitGateGo, Transform statusLabelTf)
        {
            const string LiberationSansGuid = "8f586378b4e144a9851e7b34d9b748ee";

            ExitGate gate = exitGateGo.GetComponent<ExitGate>();
            if (gate != null)
            {
                SerializedObject gateSo = new SerializedObject(gate);
                SerializedProperty labelProp = gateSo.FindProperty("statusLabel");
                if (labelProp != null)
                {
                    labelProp.objectReferenceValue = null;
                    gateSo.ApplyModifiedPropertiesWithoutUndo();
                }
            }

            TMP_Text labelText = statusLabelTf.GetComponent<TMP_Text>();
            if (labelText != null)
            {
                string fontPath = AssetDatabase.GUIDToAssetPath(LiberationSansGuid);
                TMP_FontAsset font = string.IsNullOrEmpty(fontPath)
                    ? null
                    : AssetDatabase.LoadAssetAtPath<TMP_FontAsset>(fontPath);

                if (font != null)
                {
                    labelText.font = font;
                    EditorUtility.SetDirty(labelText);
                    PrefabUtility.RecordPrefabInstancePropertyModifications(labelText);
                }

                // Scene chuẩn còn lưu m_TextStyleHashCode của nhãn; ghi đúng giá trị đó.
                SerializedObject textSo = new SerializedObject(labelText);
                SerializedProperty styleProp = textSo.FindProperty("m_TextStyleHashCode");
                if (styleProp != null)
                {
                    styleProp.intValue = -1183493901;
                    textSo.ApplyModifiedPropertiesWithoutUndo();
                    PrefabUtility.RecordPrefabInstancePropertyModifications(labelText);
                }
            }

            RectTransform labelRect = statusLabelTf as RectTransform;
            if (labelRect != null)
            {
                Vector2 anchored = labelRect.anchoredPosition;
                labelRect.anchoredPosition = new Vector2(anchored.x, anchored.y + 1f);
                PrefabUtility.RecordPrefabInstancePropertyModifications(labelRect);
                labelRect.anchoredPosition = new Vector2(anchored.x, -0f);
                PrefabUtility.RecordPrefabInstancePropertyModifications(labelRect);
                EditorUtility.SetDirty(labelRect);
            }

            MeshRenderer labelRenderer = statusLabelTf.GetComponent<MeshRenderer>();
            if (labelRenderer != null)
            {
                // Scene chuẩn lưu m_CastShadows = 0 (Off) và m_ReceiveShadows = 0 (false).
                labelRenderer.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;
                PrefabUtility.RecordPrefabInstancePropertyModifications(labelRenderer);
                labelRenderer.receiveShadows = false;
                PrefabUtility.RecordPrefabInstancePropertyModifications(labelRenderer);
                EditorUtility.SetDirty(labelRenderer);
            }

            // Scene chuẩn còn lưu MinDistance của AudioSource trên ExitGate.
            AudioSource gateAudio = exitGateGo.GetComponent<AudioSource>();
            if (gateAudio != null)
            {
                gateAudio.minDistance = 1.2917643f;
                EditorUtility.SetDirty(gateAudio);
                PrefabUtility.RecordPrefabInstancePropertyModifications(gateAudio);
            }
        }

        #endregion

        #region HUD Labels & Signs

        private static void CreateHudLabels(Transform parent)
        {
            // Giữ nhóm root '--- 07. HUD LABELS & SIGNS ---' rỗng (0 con) đồng bộ với Level_03.unity và Level03ParityCheck (239 GameObject).
        }

        #endregion

        /// <summary>
        /// Tái lập các override có giá trị trùng mặc định prefab mà scene chuẩn vẫn lưu.
        /// Cách làm: đặt giá trị lệch, LƯU scene, rồi trả về giá trị đích và LƯU lần nữa.
        /// </summary>
        private static bool ReapplyNoOpOverrides(Scene scene, string scenePath)
        {
            GameObject dp2 = FindInScene(scene, "P4_DeathPit_Block2");
            SpriteRenderer dp2Sr = dp2 != null ? dp2.GetComponent<SpriteRenderer>() : null;
            if (dp2Sr == null) return true;

            dp2Sr.flipY = true;
            PrefabUtility.RecordPrefabInstancePropertyModifications(dp2Sr);
            EditorUtility.SetDirty(dp2Sr);
            EditorSceneManager.MarkSceneDirty(scene);
            if (!EditorSceneManager.SaveScene(scene, scenePath)) return false;

            dp2Sr = FindInScene(scene, "P4_DeathPit_Block2").GetComponent<SpriteRenderer>();
            dp2Sr.flipY = false;
            PrefabUtility.RecordPrefabInstancePropertyModifications(dp2Sr);
            EditorUtility.SetDirty(dp2Sr);
            EditorSceneManager.MarkSceneDirty(scene);
            return EditorSceneManager.SaveScene(scene, scenePath);
        }

        private static GameObject FindInScene(Scene scene, string name)
        {
            foreach (GameObject root in scene.GetRootGameObjects())
            {
                Transform[] all = root.GetComponentsInChildren<Transform>(true);
                foreach (Transform t in all)
                {
                    if (t.name == name) return t.gameObject;
                }
            }
            return null;
        }

        /// <summary>
        /// Ép Unity ghi override cho từng thành phần X/Y của một Vector2, kể cả khi giá trị đích
        /// trùng giá trị mặc định của prefab. Cách làm: đặt lệch 1 đơn vị rồi trả về đúng giá trị
        /// đích; Unity ghi nhận cả hai lần là modification nên scene sinh ra khớp scene chuẩn.
        /// </summary>
        private static void ForceVector2ComponentOverride(
            Component target,
            string propertyName,
            Vector2 before,
            Vector2 after)
        {
            if (target == null) return;

            for (int axis = 0; axis < 2; axis++)
            {
                float desired = axis == 0 ? after.x : after.y;

                SerializedObject so = new SerializedObject(target);
                SerializedProperty prop = so.FindProperty(propertyName);
                if (prop == null) return;

                Vector2 v = prop.vector2Value;
                if (axis == 0) v.x = desired + 1f; else v.y = desired + 1f;
                prop.vector2Value = v;
                so.ApplyModifiedPropertiesWithoutUndo();

                so = new SerializedObject(target);
                prop = so.FindProperty(propertyName);
                v = prop.vector2Value;
                if (axis == 0) v.x = desired; else v.y = desired;
                prop.vector2Value = v;
                so.ApplyModifiedPropertiesWithoutUndo();
            }

            EditorUtility.SetDirty(target);
        }

        #region Helpers

        /// <summary>
        /// Danh sách prefab chính thức BẮT BUỘC phải có để dựng Màn 3.
        /// Thiếu bất kỳ prefab nào thì hủy dựng thay vì tạo Scene khuyết thiếu.
        /// </summary>
        private static readonly string[] RequiredPrefabNames =
        {
            "IceRoad", "Trampoline", "FallingPlatform", "FanTrap", "DeathPit", "ArrowBooster",
            "FireTrap", "SpikedBall", "MovingPlatform",
            "Fruit_Kiwi", "Fruit_Strawberry",
            "LevelStart", "ExitGate"
        };

        private static List<string> FindMissingPrefabs()
        {
            List<string> missing = new List<string>();
            foreach (string prefabName in RequiredPrefabNames)
            {
                if (LoadPrefab(prefabName) == null)
                {
                    missing.Add(prefabName);
                }
            }
            return missing;
        }

        private static GameObject InstantiatePrefab(string prefabName, Transform parent)
        {
            GameObject prefab = LoadPrefab(prefabName);
            if (prefab == null) return null;
            return (GameObject)PrefabUtility.InstantiatePrefab(prefab, parent);
        }

        private static GameObject LoadPrefab(string prefabName)
        {
            string path = $"{PrefabsTrapsDir}/{prefabName}.prefab";
            GameObject go = AssetDatabase.LoadAssetAtPath<GameObject>(path);
            if (go != null) return go;

            path = $"{PrefabsDir}/{prefabName}.prefab";
            go = AssetDatabase.LoadAssetAtPath<GameObject>(path);
            if (go != null) return go;

            Debug.LogError($"[Level03SceneBuilder] Không tìm thấy Prefab chuẩn tại: {PrefabsTrapsDir}/{prefabName}.prefab hoặc {path}");
            return null;
        }

        /// <summary>
        /// Thêm 1 sprite vào texture (nếu chưa có) hoặc cập nhật rect/border, đặt mesh FullRect, giữ nguyên các sprite cũ và GUID của chúng.
        /// </summary>
        private static Sprite EnsureExtraSprite(string texturePath, string spriteName, Rect rect, Vector4 border)
        {
            TextureImporter importer = AssetImporter.GetAtPath(texturePath) as TextureImporter;
            if (importer == null) return null;

            TextureImporterSettings settings = new TextureImporterSettings();
            importer.ReadTextureSettings(settings);
            if (settings.spriteMeshType != SpriteMeshType.FullRect)
            {
                settings.spriteMeshType = SpriteMeshType.FullRect;
                importer.SetTextureSettings(settings);
                importer.SaveAndReimport();
            }

            Sprite existing = LoadFirstSprite(texturePath, spriteName);
            if (existing != null && existing.name == spriteName) return existing;

            SpriteDataProviderFactories factory = new SpriteDataProviderFactories();
            factory.Init();
            ISpriteEditorDataProvider provider = factory.GetSpriteEditorDataProviderFromObject(importer);
            if (provider == null) return null;
            provider.InitSpriteEditorDataProvider();

            List<SpriteRect> rects = new List<SpriteRect>(provider.GetSpriteRects());
            SpriteRect block = new SpriteRect
            {
                name = spriteName,
                rect = rect,
                alignment = SpriteAlignment.Center,
                pivot = new Vector2(0.5f, 0.5f),
                border = border,
                spriteID = GUID.Generate()
            };
            rects.Add(block);
            provider.SetSpriteRects(rects.ToArray());

            ISpriteNameFileIdDataProvider nameProvider = provider.GetDataProvider<ISpriteNameFileIdDataProvider>();
            if (nameProvider != null)
            {
                List<SpriteNameFileIdPair> pairs = new List<SpriteNameFileIdPair>(nameProvider.GetNameFileIdPairs());
                pairs.Add(new SpriteNameFileIdPair(block.name, block.spriteID));
                nameProvider.SetNameFileIdPairs(pairs);
            }

            provider.Apply();
            importer.SaveAndReimport();

            return LoadFirstSprite(texturePath, spriteName);
        }

        private static Sprite LoadFirstSprite(string texturePath, string fallbackName)
        {
            UnityEngine.Object[] assets = AssetDatabase.LoadAllAssetsAtPath(texturePath);
            foreach (var asset in assets)
            {
                if (asset is Sprite s && s.name == fallbackName) return s;
            }

            foreach (var asset in assets)
            {
                if (asset is Sprite s) return s;
            }

            return null;
        }

        private static void EnsureDirectory(string path)
        {
            if (!Directory.Exists(path))
            {
                Directory.CreateDirectory(path);
                AssetDatabase.Refresh();
            }
        }

        #endregion
    }
}
#endif
