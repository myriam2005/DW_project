-- Vérifie les données
SELECT COUNT(*) AS Staging FROM Staging_Sales;
SELECT COUNT(*) AS Fact FROM Fact_Sales;

-- Vérifie le log d'erreurs (doit être vide si succès)
SELECT * FROM Log_ETL ORDER BY ExecutionDate DESC;