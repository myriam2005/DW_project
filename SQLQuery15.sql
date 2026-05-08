UPDATE API_Products
SET normalized_category = CASE 
    WHEN category LIKE '%laptop%' OR category LIKE '%phone%' 
         OR category LIKE '%tablet%' THEN 'Electronics'
    WHEN category LIKE '%shirt%' OR category LIKE '%dress%' 
         OR category LIKE '%jean%' THEN 'Clothing'
    WHEN category LIKE '%beauty%' OR category LIKE '%fragrance%' 
         OR category LIKE '%skin%' THEN 'Beauty'
    WHEN category LIKE '%sport%' OR category LIKE '%gym%' THEN 'Sports'
    WHEN category LIKE '%furniture%' OR category LIKE '%kitchen%' THEN 'Home'
    ELSE 'Other'
END;