import os
import pandas as pd

RAW_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw')

class Extract():
    def __init__(self):
        pass

    def extract(self):
        customers = pd.read_csv(os.path.join(RAW_DIR, 'customers.csv'))
        products = pd.read_csv(os.path.join(RAW_DIR, 'products.csv'))
        orders = pd.read_csv(os.path.join(RAW_DIR, 'orders.csv'))
        order_items = pd.read_csv(os.path.join(RAW_DIR, 'order_items.csv'))
        return customers, products, orders, order_items