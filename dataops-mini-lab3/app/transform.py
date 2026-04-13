import os 
import pandas as pd

class Transform:
    def __init__(self):
        pass

    def transform(self, customers, products, orders, order_items):
        customers['signup_date'] = pd.to_datetime(customers['signup_date'])
        orders['order_date'] = pd.to_datetime(orders['order_date'])
        order_items['quantity'] = order_items['quantity'].fillna(1).astype(int)
        order_items['unit_price'] = order_items['unit_price'].fillna(0).astype(float)

        customers = customers.dropna()
        products = products.dropna()
        orders = orders.dropna()
        order_items = order_items.dropna()

        order_items['total'] = order_items['quantity'] * order_items['unit_price']

        df = order_items.merge(orders, on='order_id', how='left') \
                    .merge(customers, on='customer_id', how='left') \
                    .merge(products, on='product_id', how='left')

        df_analitica = df[['order_item_id', 'order_id', 'order_date', 'customer_id', 'customer_name', 'city', 'state',
                        'product_id', 'product_name', 'category', 'quantity', 'unit_price', 'total', 'status']]
        return customers, products, orders, order_items, df, df_analitica