from flask import Flask
from sqlalchemy import create_engine, inspect
import pandas as pd
import os

app = Flask(__name__)

# ✅ Get absolute path (VERY IMPORTANT FIX)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Adjust path based on your structure:
# scripts/api.py → ../database/stock_analytics.db
db_path = os.path.join(BASE_DIR, "..", "database", "stock_analytics.db")

# ✅ Create engine
engine = create_engine(f"sqlite:///{db_path}")

# ✅ Debug: Check tables at startup
try:
    inspector = inspect(engine)
    print("✅ Connected to DB at:", db_path)
    print("✅ Available tables:", inspector.get_table_names())
except Exception as e:
    print("❌ DB Connection Error:", e)


# -----------------------------
# API 1: Get All Products
# -----------------------------
@app.route('/products', methods=['GET'])
def get_products():
    try:
        query = "SELECT * FROM dim_product"
        df = pd.read_sql(query, engine)
        return df.to_json(orient='records')
    except Exception as e:
        return {"error": str(e)}


# -----------------------------
# API 2: Total Stock per Product
# -----------------------------
@app.route('/stock-summary', methods=['GET'])
def stock_summary():
    try:
        query = """
        SELECT p.product_name, SUM(f.stock_quantity) AS total_stock
        FROM fact_inventory f
        JOIN dim_product p
        ON f.product_id = p.product_id
        GROUP BY p.product_name
        """
        df = pd.read_sql(query, engine)
        return df.to_json(orient='records')
    except Exception as e:
        return {"error": str(e)}


# -----------------------------
# API 3: Low Stock Alert
# -----------------------------
@app.route('/low-stock', methods=['GET'])
def low_stock():
    try:
        query = """
        SELECT p.product_name, f.stock_quantity, f.reorder_level
        FROM fact_inventory f
        JOIN dim_product p
        ON f.product_id = p.product_id
        WHERE f.stock_quantity < f.reorder_level
        """
        df = pd.read_sql(query, engine)
        return df.to_json(orient='records')
    except Exception as e:
        return {"error": str(e)}


# -----------------------------
# Health Check API (optional)
# -----------------------------
@app.route('/')
def home():
    return {
        "status": "API is running",
        "database": db_path
    }


# -----------------------------
# Run Server
# -----------------------------
if __name__ == '__main__':
    app.run(debug=True)
