# DataOps Mini Lab 3 — Pipeline ETL Batch

Este projeto simula um pipeline ETL batch de e-commerce, gerando dados sintéticos, processando-os e carregando em um banco analítico local (SQLite3).

## Estrutura dos diretórios

```
dataops-mini-lab3/
├── app/
│   ├── generate_fake_data.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── main.py
│   └── analytics_queries.py
├── data/
│   ├── raw/
│   │   ├── customers.csv
│   │   ├── products.csv
│   │   ├── orders.csv
│   │   └── order_items.csv
│   └── warehouse.db
```

## Como rodar o projeto

1. **Crie o ambiente virtual e instale as dependências:**

```bash
python -m venv .venv
.venv\Scripts\activate  
```

2. **Gere os dados sintéticos:**

```bash
python app/generate_fake_data.py
```

3. **Execute o pipeline ETL:**

```bash
python app/main.py
```

4. **Rode as consultas analíticas:**

```bash
python app/analytics_queries.py
```

---

## Resultados das consultas

### Faturamento total por mês

|    mes    | faturamento   |
|-----------|--------------|
| 2024-04   |  762079.69   |
| 2024-05   | 1584242.92   |
| 2024-06   | 1617566.09   |
| 2024-07   | 1792493.10   |
| 2024-08   | 1795377.38   |
| 2024-09   | 1670042.04   |
| 2024-10   | 1340717.58   |
| 2024-11   | 1780293.12   |
| 2024-12   | 1667463.18   |
| 2025-01   | 1754777.31   |
| 2025-02   | 1297563.24   |
| 2025-03   | 1711868.96   |
| 2025-04   | 1710341.60   |
| 2025-05   | 1619241.03   |
| 2025-06   | 1629836.44   |
| 2025-07   | 1718331.30   |
| 2025-08   | 1906434.69   |
| 2025-09   | 1629745.43   |
| 2025-10   | 1470039.83   |
| 2025-11   | 1712467.67   |
| 2025-12   | 1630125.35   |
| 2026-01   | 1636155.15   |
| 2026-02   | 1490275.27   |
| 2026-03   | 1590291.76   |
| 2026-04   |  584448.74   |

### Faturamento por categoria

|   category    | faturamento   |
|---------------|--------------|
| Roupas        | 7053695.28   |
| Eletrônicos   | 6793776.15   |
| Brinquedos    | 5436139.13   |
| Casa          | 5150930.44   |
| Esporte       | 5084654.96   |
| Beleza        | 5041002.43   |
| Livros        | 4542020.48   |

### Quantidade de pedidos por estado

| state | qtd_pedidos |
|-------|-------------|
| RJ    | 408         |
| RS    | 391         |
| GO    | 389         |
| SC    | 375         |
| AP    | 358         |
| PI    | 344         |
| AC    | 344         |
| RR    | 339         |
| CE    | 335         |
| TO    | 327         |
| DF    | 322         |
| SP    | 317         |
| MG    | 317         |
| MA    | 316         |
| BA    | 312         |
| RO    | 311         |
| AM    | 309         |
| AL    | 306         |
| PA    | 292         |
| MT    | 292         |
| MS    | 292         |
| PR    | 290         |
| ES    | 284         |
| RN    | 283         |
| SE    | 281         |
| PE    | 260         |
| PB    | 247         |

### Top 10 ticket médio por cliente

| customer_id | customer_name           | ticket_medio |
|-------------|------------------------|--------------|
| 819         | Isis Araújo            | 28793.02     |
| 2856        | Josué Lopes            | 27592.15     |
| 2359        | Ana Vitória Leão       | 25818.82     |
| 1040        | Maria Cecília Cardoso  | 25768.34     |
| 1594        | Brayan Pinto           | 25703.20     |
| 2121        | Maria Isis Jesus       | 25096.71     |
| 883         | Augusto Pinto          | 24078.47     |
| 682         | Stella da Costa        | 23962.03     |
| 312         | Sr. Kaique Guerra      | 23891.78     |
| 410         | Isis Freitas           | 23426.60     |

### Top 10 produtos mais vendidos

| product_id | product_name   | qtd_vendida |
|------------|---------------|-------------|
| 10         | Quas_10       | 207         |
| 64         | Deleniti_64   | 205         |
| 62         | Doloremque_62 | 197         |
| 165        | Nemo_165      | 193         |
| 32         | Tempore_32    | 191         |
| 201        | Veritatis_201 | 187         |
| 8          | Suscipit_8    | 183         |
| 199        | Libero_199    | 183         |
| 207        | Minus_207     | 183         |
| 217        | Nesciunt_217  | 181         |

---

Projeto desenvolvido para fins educacionais em DataOps.
