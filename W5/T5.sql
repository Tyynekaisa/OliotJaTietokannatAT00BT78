SELECT
    receipt.cashier,
    receipt.created_at AS receipt_date,
    product.name AS product_name,
    product.price_per_kilo,
    product_receipt.amount
FROM 
    receipt
JOIN
    product_receipt ON receipt.id = product_receipt.receipt_id
JOIN
    product ON product_receipt.product_id = product.id
WHERE
    receipt.cashier = 'Vincent'
ORDER BY
    receipt.created_at DESC;
