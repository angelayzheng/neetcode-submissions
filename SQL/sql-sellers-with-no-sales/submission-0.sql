SELECT seller_name
FROM seller
WHERE NOT EXISTS (
    SELECT 1
    FROM (
        SELECT seller_id
        FROM orders
        WHERE sale_date >= '2020-01-01' AND sale_date < '2021-01-01'
    ) AS sellers_2020
    WHERE seller.seller_id = sellers_2020.seller_id
)
ORDER BY seller_name ASC;