-- RB-11, Requester: Product / Merchandising
-- "How concentrated is our catalog? Do a Pareto: how few categories make 80%
--  of revenue?"
WITH category_revenue AS (
    SELECT
        p.product_category_english AS category,
        SUM(i.price)               AS revenue
    FROM order_items i
    JOIN products p ON p.product_id = i.product_id
    WHERE p.product_category_english IS NOT NULL
    GROUP BY p.product_category_english
),
ranked AS (
    SELECT
        category, revenue,
        SUM(revenue) OVER (ORDER BY revenue DESC)        AS cumulative_revenue,
        SUM(revenue) OVER ()                             AS total_revenue,
        ROW_NUMBER() OVER (ORDER BY revenue DESC)        AS rnk
    FROM category_revenue
)
SELECT
    rnk, category,
    ROUND(revenue / 1000, 1)                             AS revenue_thousands,
    ROUND(100 * cumulative_revenue / total_revenue, 1)   AS cumulative_share_pct
FROM ranked
WHERE 100 * (cumulative_revenue - revenue) / total_revenue < 80  -- categories up to the 80% line
ORDER BY rnk;
