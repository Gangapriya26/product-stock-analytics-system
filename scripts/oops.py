import pandas as pd
from sqlalchemy import create_engine


class InventoryDB:

    def __init__(self, db_path):
        # Connect to database
        self.engine = create_engine(db_path)

    def get_low_stock_alert(self):
        # Low stock query
        query = """
        SELECT 
            p.product_name, 
            f.stock_quantity, 
            f.reorder_level
        FROM fact_inventory f
        JOIN dim_product p 
        ON f.product_id = p.product_id
        WHERE f.stock_quantity < f.reorder_level
        """
        return pd.read_sql(query, self.engine)



if __name__ == "__main__":

    db = InventoryDB("sqlite:///database/stock_analytics.db")

    low_stock = db.get_low_stock_alert()

    print("Low Stock Alert:")
    print(low_stock.head())