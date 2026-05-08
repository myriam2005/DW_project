UPDATE Staging_Sales
SET DateKey = CONVERT(INT, FORMAT(CAST(SaleDate AS DATE), 'yyyyMMdd'));