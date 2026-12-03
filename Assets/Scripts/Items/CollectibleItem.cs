using System.Collections;
using OneHitDown.Core;
using OneHitDown.Player;
using UnityEngine;

namespace OneHitDown.Items
{
    public enum FruitType
    {
        Apple,
        Bananas,
        Kiwi,
        Orange,
        Pineapple,
        Cherries,
        Melon,
        Strawberry
    }

    [RequireComponent(typeof(SpriteRenderer), typeof(CircleCollider2D))]
    public sealed class CollectibleItem : MonoBehaviour, IResettable
    {
        [SerializeField] private FruitType fruitType = FruitType.Apple;
        [SerializeField] private bool countsAsRelic = true;
        [SerializeField] private int scoreValue = 100;
        [SerializeField] private GameObject collectedVfxPrefab;
        [SerializeField] private Sprite[] collectedFrames;             // Chuỗi sprite hiệu ứng Collected.png (32×32)
        [SerializeField] private float collectedFrameDuration = 0.05f;   // Thời lượng mỗi khung hình (20 FPS)

        private SpriteRenderer spriteRenderer;
        private Collider2D itemCollider;
        private Sprite originalSprite;
        private Coroutine collectedVfxRoutine;
        private bool isCollected;

        public FruitType Type => fruitType;
        public int ScoreValue => scoreValue;
        public bool CountsAsRelic => countsAsRelic;

        private void Awake()
        {
            spriteRenderer = GetComponent<SpriteRenderer>();
            itemCollider = GetComponent<Collider2D>();
            itemCollider.isTrigger = true;
            originalSprite = spriteRenderer.sprite;
        }

        private void OnDisable()
        {
            if (collectedVfxRoutine != null)
            {
                StopCoroutine(collectedVfxRoutine);
                collectedVfxRoutine = null;
            }
        }

        private void OnTriggerEnter2D(Collider2D col)
        {
            if (isCollected || !col.CompareTag("Player"))
            {
                return;
            }

            Collect();
        }

        public void Collect()
        {
            if (isCollected)
            {
                return;
            }

            isCollected = true;
            itemCollider.enabled = false;

            if (GameManager.Instance != null)
            {
                GameManager.Instance.OnRelicCollected(scoreValue, countsAsRelic);
            }

            if (collectedVfxPrefab != null)
            {
                GameObject vfx = Instantiate(collectedVfxPrefab, transform.position, Quaternion.identity);
                Destroy(vfx, 0.5f);
                spriteRenderer.enabled = false;
            }
            else if (collectedFrames != null && collectedFrames.Length > 0 && isActiveAndEnabled)
            {
                if (collectedVfxRoutine != null)
                {
                    StopCoroutine(collectedVfxRoutine);
                }

                collectedVfxRoutine = StartCoroutine(PlayCollectedFramesRoutine());
            }
            else
            {
                spriteRenderer.enabled = false;
            }
        }

        /// <summary>Phát tuần tự các frame hiệu ứng Collected tại chỗ rồi ẩn quả (Zero-GC).</summary>
        private IEnumerator PlayCollectedFramesRoutine()
        {
            float frameDuration = Mathf.Max(0.01f, collectedFrameDuration);
            for (int i = 0; i < collectedFrames.Length; i++)
            {
                if (collectedFrames[i] != null)
                {
                    spriteRenderer.sprite = collectedFrames[i];
                }

                float elapsed = 0f;
                while (elapsed < frameDuration)
                {
                    elapsed += Time.deltaTime;
                    yield return null;
                }
            }

            spriteRenderer.enabled = false;
            if (originalSprite != null)
            {
                spriteRenderer.sprite = originalSprite;
            }

            collectedVfxRoutine = null;
        }

        public void ResetState()
        {
            if (collectedVfxRoutine != null)
            {
                StopCoroutine(collectedVfxRoutine);
                collectedVfxRoutine = null;
            }

            isCollected = false;
            if (originalSprite != null)
            {
                spriteRenderer.sprite = originalSprite;
            }

            spriteRenderer.enabled = true;
            itemCollider.enabled = true;
        }
    }
}
