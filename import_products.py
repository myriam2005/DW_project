import pandas as pd
import pyodbc

# Lire le CSV
df = pd.read_csv(r'C:\Users\M16\Downloads\archive (1)\flipkard.csv')

# Garder seulement les colonnes utiles
df = df[['product_id', 'product_name', 'category', 'brand', 'final_price']]

# Renommer les colonnes
df.columns = ['ProductID', 'ProductName', 'Category', 'Brand', 'Price']

# Nettoyer
df = df.dropna()
df = df.drop_duplicates(subset='ProductID')

# Connecter à SQL Server
conn = pyodbc.connect('DRIVER={ODBC Driver 17 for SQL Server};SERVER=localhost;DATABASE=DW_Ecommerce;Trusted_Connection=yes')
cursor = conn.cursor()

# Insérer les données
for _, row in df.iterrows():
    cursor.execute("INSERT INTO Dim_Product (ProductID, ProductName, Category, Brand, Price) VALUES (?,?,?,?,?)",
                   row.ProductID, row.ProductName, row.Category, row.Brand, str(row.Price))

conn.commit()
print(f"✅ {len(df)} produits importés !")