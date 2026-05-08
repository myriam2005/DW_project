UPDATE Fact_Sales
SET DateKey = CONVERT(INT, FORMAT(SaleDate, 'yyyyMMdd'));