USE DW_Ecommerce;

SELECT COUNT(*) AS Staging FROM Staging_Sales;
SELECT COUNT(*) AS Fact FROM Fact_Sales;
SELECT * FROM Log_ETL ORDER BY ExecutionDate DESC;