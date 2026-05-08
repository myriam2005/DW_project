USE DW_Ecommerce;

CREATE TABLE Log_ETL (
    LogID INT IDENTITY(1,1) PRIMARY KEY,
    JobName VARCHAR(100),
    StepName VARCHAR(100),
    ErrorMessage NVARCHAR(MAX),
    ExecutionDate DATETIME DEFAULT GETDATE(),
    Status VARCHAR(20) DEFAULT 'ERROR'
);