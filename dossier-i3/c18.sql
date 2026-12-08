SELECT COALESCE(SUM(o.quantity_product * p.price), 0) AS revenue_cents
FROM orders AS o
JOIN product AS p ON p.product_id = o.product_id
JOIN customers AS c ON c.customer_id = o.customer_id
WHERE o.date >= '2026-05-01 00:00:00'
  AND o.date < '2026-06-01 00:00:00'
  AND CAST(strftime('%Y', o.date) AS INTEGER)
      - CAST(strftime('%Y', c.birth_date) AS INTEGER)
      - (strftime('%m-%d', o.date) < strftime('%m-%d', c.birth_date)) = 25;
