-- RB-08, Requester: Customer Experience
-- "Which categories delight and which disappoint? Best and worst five by
--  average review score (with enough reviews to trust)."
WITH category_scores AS (
    SELECT
        p.product_category_english      AS category,
        COUNT(DISTINCT o.order_id)      AS reviewed_orders,
        ROUND(AVG(r.review_score), 2)   AS avg_score
    FROM order_items i
    JOIN products p       ON p.product_id = i.product_id
    JOIN orders o         ON o.order_id = i.order_id
    JOIN order_reviews r  ON r.order_id = o.order_id
    WHERE p.product_category_english IS NOT NULL
    GROUP BY p.product_category_english
    HAVING COUNT(DISTINCT o.order_id) >= 300
),
ranked AS (
    SELECT category, reviewed_orders, avg_score,
           RANK() OVER (ORDER BY avg_score DESC) AS best_rank,
           RANK() OVER (ORDER BY avg_score ASC)  AS worst_rank
    FROM category_scores
)
SELECT CASE WHEN best_rank <= 5 THEN 'top 5' ELSE 'bottom 5' END AS bucket,
       category, reviewed_orders, avg_score
FROM ranked
WHERE best_rank <= 5 OR worst_rank <= 5
ORDER BY avg_score DESC;
