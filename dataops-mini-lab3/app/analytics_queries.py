import os
import sqlite3
import pandas as pd

WAREHOUSE_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'warehouse.db')

QUERIES = {
    'faturamento_total_por_mes': '''
        SELECT strftime('%Y-%m', order_date) AS mes, SUM(total) AS faturamento
        FROM fact_orders_analytics
        WHERE status = 'entregue'
        GROUP BY mes
        ORDER BY mes;
    ''',
    'faturamento_por_categoria': '''
        SELECT category, SUM(total) AS faturamento
        FROM fact_orders_analytics
        WHERE status = 'entregue'
        GROUP BY category
        ORDER BY faturamento DESC;
    ''',
    'qtd_pedidos_por_estado': '''
        SELECT state, COUNT(DISTINCT order_id) AS qtd_pedidos
        FROM fact_orders_analytics
        GROUP BY state
        ORDER BY qtd_pedidos DESC;
    ''',
    'ticket_medio_por_cliente': '''
        SELECT customer_id, customer_name, ROUND(SUM(total)/COUNT(DISTINCT order_id),2) AS ticket_medio
        FROM fact_orders_analytics
        WHERE status = 'entregue'
        GROUP BY customer_id, customer_name
        ORDER BY ticket_medio DESC
        LIMIT 10;
    ''',
    'top_10_produtos_mais_vendidos': '''
        SELECT product_id, product_name, SUM(quantity) AS qtd_vendida
        FROM fact_orders_analytics
        WHERE status = 'entregue'
        GROUP BY product_id, product_name
        ORDER BY qtd_vendida DESC
        LIMIT 10;
    '''
}

def run_query(query):
    conn = sqlite3.connect(WAREHOUSE_PATH)
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def main():
    print('Faturamento total por mês:')
    print(run_query(QUERIES['faturamento_total_por_mes']))
    print('\nFaturamento por categoria:')
    print(run_query(QUERIES['faturamento_por_categoria']))
    print('\nQuantidade de pedidos por estado:')
    print(run_query(QUERIES['qtd_pedidos_por_estado']))
    print('\nTop 10 ticket médio por cliente:')
    print(run_query(QUERIES['ticket_medio_por_cliente']))
    print('\nTop 10 produtos mais vendidos:')
    print(run_query(QUERIES['top_10_produtos_mais_vendidos']))

if __name__ == '__main__':
    main()
