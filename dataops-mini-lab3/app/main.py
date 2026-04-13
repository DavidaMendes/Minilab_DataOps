from extract import Extract
from transform import Transform
from load import Load


def run_etl():
    extractor = Extract()
    transformer = Transform()
    loader = Load()
    
    customers, products, orders, order_items = extractor.extract()
    customers, products, orders, order_items, df, df_analitica = transformer.transform(customers, products, orders, order_items)
    loader.load_to_sqlite(customers, products, orders, order_items, df, df_analitica)

if __name__ == '__main__':
    run_etl()
