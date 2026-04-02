# ANAC Brazil — Big Data Analysis

![PySpark](https://img.shields.io/badge/PySpark-3.x-blue)
![Docker](https://img.shields.io/badge/Docker-compose-green)
![Dataset](https://img.shields.io/badge/Dataset-%2B1GB-orange)

Análise de voos domésticos e internacionais do Brasil com pipeline completo:
ingestão CSV → Parquet, cluster Spark em Docker, EDA e modelos preditivos.

---

## Dataset

| | |
|---|---|
| Registros | ~18M voos (2000–2024) |
| Tamanho | >1 GB CSV |
| Colunas | 100+ (operacionais e financeiras) |
| Tarefa | Classificação — Doméstico vs Internacional |

## Estrutura

```
big/
├── docker-compose.yml
├── jobs/
│   └── eda_anac.py
├── notebooks/
│   ├── 01_ingestion.ipynb
│   ├── 02_eda.ipynb
│   └── 03_models.ipynb
└── data/
    └── anac_brazil.parquet
```

## Parte 1 — Ambiente Big Data

```bash
docker compose up -d
docker compose logs spark-worker | grep registered
docker compose exec spark-worker \
  /opt/spark/bin/spark-submit \
  --master spark://spark-master:7077 \
  /jobs/eda_anac.py
```

Spark UI: http://localhost:8080

## Parte 2 — Pré-processamento e EDA

- Conversão CSV → Parquet com schema estável (2-pass scan)
- Tratamento de `big int overflow` e colunas com tipos mistos
- Features: origem, destino, empresa, distância, equipamento

## Parte 3 — Modelos

| Modelo | Tipo |
|---|---|
| Decision Tree | Baseline interpretável |
| Logistic Regression | Linear, comparação |
| MLP Neural Network | PySpark MLlib |

Métricas: Accuracy, F1-score, Matriz de confusão.

## Requisitos

```bash
docker >= 24.0 && docker compose >= 2.0
pip install pyarrow pandas pyspark
```

---
Fonte: ANAC — Agência Nacional de Aviação Civil