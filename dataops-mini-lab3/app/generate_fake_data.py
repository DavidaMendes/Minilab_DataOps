import os
import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta

RAW_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw')
os.makedirs(RAW_DIR, exist_ok=True)
fake = Faker('pt_BR')

def generate_customers(n=3000):
    customers = []
    for i in range(1, n+1):
        customers.append({
            'customer_id': i,
            'customer_name': fake.name(),
            'city': fake.city(),
            'state': fake.estado_sigla(),
            'signup_date': fake.date_between(start_date='-3y', end_date='today')
        })
    return pd.DataFrame(customers)

def generate_products(n=300):
    categories = ['Eletrônicos', 'Roupas', 'Livros', 'Casa', 'Brinquedos', 'Beleza', 'Esporte']
    products = []
    for i in range(1, n+1):
        products.append({
            'product_id': i,
            'product_name': f"{fake.word().capitalize()}_{i}", 
            'category': random.choice(categories),
            'price': round(random.uniform(10, 2000), 2)
        })
    return pd.DataFrame(products)

def generate_orders(n=10000, customer_ids=None):
    statuses = ['entregue', 'cancelado', 'em processamento', 'enviado']
    orders = []
    for i in range(1, n+1):
        orders.append({
            'order_id': i,
            'customer_id': random.choice(customer_ids),
            'order_date': fake.date_between(start_date='-2y', end_date='today'),
            'status': random.choices(statuses, weights=[0.7, 0.1, 0.1, 0.1])[0]
        })
    return pd.DataFrame(orders)

def generate_order_items(n=20000, order_ids=None, product_ids=None, products_df=None):
    order_items = []
    for i in range(1, n+1):
        order_id = random.choice(order_ids)
        product_id = random.choice(product_ids)
        quantity = random.randint(1, 5)
        unit_price = float(products_df.loc[products_df['product_id'] == product_id, 'price'].values[0])
        order_items.append({
            'order_item_id': i,
            'order_id': order_id,
            'product_id': product_id,
            'quantity': quantity,
            'unit_price': unit_price
        })
    return pd.DataFrame(order_items)

def main():
    customers = generate_customers()
    customers.to_csv(os.path.join(RAW_DIR, 'customers.csv'), index=False)

    products = generate_products()
    products.to_csv(os.path.join(RAW_DIR, 'products.csv'), index=False)

    orders = generate_orders(customer_ids=customers['customer_id'].tolist())
    orders.to_csv(os.path.join(RAW_DIR, 'orders.csv'), index=False)

    order_items = generate_order_items(order_ids=orders['order_id'].tolist(), product_ids=products['product_id'].tolist(), products_df=products)
    order_items.to_csv(os.path.join(RAW_DIR, 'order_items.csv'), index=False)

    print('CSVs gerados em', RAW_DIR)

if __name__ == '__main__':
    main()
