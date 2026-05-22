import pandas as pd
from sqlalchemy import create_engine

# ------------------------
# Step 1: Read CSV
# ------------------------
df = pd.read_csv("data/inventory_data.csv")

# ------------------------
# Step 2: Connect to DB
# ------------------------
engine = create_engine("sqlite:///database/stock_analytics.db")

# ------------------------
# Product Dimension
# ------------------------
dim_product = df[['product_id', 'product_name', 'category']].drop_duplicates().reset_index(drop=True)
dim_product = dim_product[['product_id', 'product_name', 'category']]
dim_product.to_sql('dim_product', engine, if_exists='replace', index=False)

# ------------------------
# Warehouse Dimension
# ------------------------
dim_warehouse = df[['warehouse_id']].drop_duplicates().reset_index(drop=True)
dim_warehouse['warehouse_key'] = dim_warehouse.index + 1
dim_warehouse.to_sql('dim_warehouse', engine, if_exists='replace', index=False)

# ------------------------
# Date Dimension
# ------------------------
df['date'] = pd.to_datetime(df['date'])

dim_date = df[['date']].drop_duplicates().reset_index(drop=True)
dim_date['date_id'] = dim_date.index + 1
dim_date['year'] = dim_date['date'].dt.year
dim_date['month'] = dim_date['date'].dt.month
dim_date['day'] = dim_date['date'].dt.day

dim_date.to_sql('dim_date', engine, if_exists='replace', index=False)

# ------------------------
# Mapping IDs to Fact Table
# ------------------------
df = df.merge(dim_warehouse, on='warehouse_id')
df = df.merge(dim_date, on='date')

# ------------------------
# Fact Table
# ------------------------
fact_inventory = df[[
    'product_id',
    'warehouse_key',
    'date_id',
    'stock_quantity',
    'reorder_level'
]]

fact_inventory.to_sql(
    'fact_inventory',
    engine,
    if_exists='replace',
    index=False
)

print("Star Schema Created Successfully!")