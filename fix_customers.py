import pandas as pd
import pyodbc

df = pd.read_csv(r'C:\Users\M16\Downloads\archive (2)\ecommerce_customer_churn_dataset.csv')

# Garder colonnes utiles
df = df[['Age', 'Gender', 'Country', 'City', 'Total_Purchases', 'Average_Order_Value', 'Lifetime_Value']]
df = df.dropna()
df = df.head(5000)  # 5000 vrais clients

conn = pyodbc.connect('DRIVER={ODBC Driver 17 for SQL Server};SERVER=localhost;DATABASE=DW_Ecommerce;Trusted_Connection=yes')
cursor = conn.cursor()

# Recréer Dim_Customer avec plus de colonnes
cursor.execute("DELETE FROM Fact_Sales")
cursor.execute("DELETE FROM Dim_Customer")

# Ajouter colonnes manquantes si nécessaire
try:
    cursor.execute("ALTER TABLE Dim_Customer ADD Total_Purchases INT")
    cursor.execute("ALTER TABLE Dim_Customer ADD Average_Order_Value FLOAT")
    cursor.execute("ALTER TABLE Dim_Customer ADD Lifetime_Value FLOAT")
    conn.commit()
    print("Colonnes ajoutées !")
except:
    print("Colonnes déjà existantes, on continue...")

count = 0
for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO Dim_Customer (Age, Gender, Country, City, Total_Purchases, Average_Order_Value, Lifetime_Value) 
        VALUES (?,?,?,?,?,?,?)
    """,
        str(int(row.Age)), str(row.Gender), str(row.Country), str(row.City),
        int(row.Total_Purchases), float(row.Average_Order_Value), float(row.Lifetime_Value))
    count += 1

conn.commit()
print(f"✅ {count} vrais clients importés !")