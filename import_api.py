import requests
import pyodbc
import json

print("Connexion a DummyJSON API...")
all_products = []

for page in range(0, 5):
    url = f"https://dummyjson.com/products?limit=20&skip={page*20}"
    try:
        response = requests.get(url, timeout=15)
        data = response.json()
        products = data.get('products', [])
        all_products.extend(products)
        print(f"Page {page+1} : {len(products)} produits")
    except Exception as e:
        print(f"Page {page+1} erreur : {e}")

with open(r'C:\Users\M16\Downloads\api_products.json', 'w', encoding='utf-8') as f:
    json.dump(all_products, f, indent=2, ensure_ascii=False)

conn = pyodbc.connect('DRIVER={ODBC Driver 17 for SQL Server};SERVER=localhost;DATABASE=DW_Ecommerce;Trusted_Connection=yes')
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS API_Products")
cursor.execute("""
CREATE TABLE API_Products (
    id INT PRIMARY KEY,
    product_name VARCHAR(200),
    brand VARCHAR(100),
    category VARCHAR(100),
    price FLOAT,
    rating FLOAT,
    stock INT
)
""")

count = 0
for p in all_products:
    try:
        cursor.execute("INSERT INTO API_Products VALUES (?,?,?,?,?,?,?)",
            p['id'], p['title'][:200], p.get('brand', 'Unknown')[:100],
            p.get('category', 'Unknown')[:100], p.get('price', 0),
            p.get('rating', 0), p.get('stock', 0))
        count += 1
    except:
        pass

conn.commit()
print(f"✅ {count} produits importes depuis DummyJSON API !")