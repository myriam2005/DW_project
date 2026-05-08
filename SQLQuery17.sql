USE DW_Ecommerce;
GO

-- Créer la colonne d'abord
ALTER TABLE API_Products ADD normalized_category VARCHAR(50);
GO

-- Ensuite mettre à jour
UPDATE API_Products
SET normalized_category = CASE 
    WHEN category = 'electronics' THEN 'Electronics'
    WHEN category = 'clothing' THEN 'Clothing'
    WHEN category = 'sports' THEN 'Sports'
    WHEN category = 'kitchen' THEN 'Home & Kitchen'
    WHEN category = 'beauty' THEN 'Beauty'
    ELSE 'Other'
END;

-- Vérifier
SELECT category, normalized_category, COUNT(*) AS nb
FROM API_Products
GROUP BY category, normalized_category
ORDER BY normalized_category;