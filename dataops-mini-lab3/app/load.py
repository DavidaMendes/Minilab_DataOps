import os
import pandas as pd
import sqlite3

WAREHOUSE_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'warehouse.db')
os.makedirs(os.path.dirname(WAREHOUSE_PATH), exist_ok=True)

class Load:
    def  __init__(self):
        pass

    def load_to_sqlite(self, customers, products, orders, order_items, df, df_analitica):
        conn = sqlite3.connect(WAREHOUSE_PATH)
        customers.to_sql('customers_raw', conn, if_exists='replace', index=False)
        products.to_sql('products_raw', conn, if_exists='replace', index=False)
        orders.to_sql('orders_raw', conn, if_exists='replace', index=False)
        order_items.to_sql('order_items_raw', conn, if_exists='replace', index=False)
        df.to_sql('fact_orders_treated', conn, if_exists='replace', index=False)
        df_analitica.to_sql('fact_orders_analytics', conn, if_exists='replace', index=False)
        conn.close()

        print(f'Base carregada em {WAREHOUSE_PATH}')