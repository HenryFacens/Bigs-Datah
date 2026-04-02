from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("ANAC-EDA")
    .getOrCreate()
)

df = spark.read.parquet("/data/anac_brazil.parquet")

print(f"Total de registros: {df.count()}")
print(f"Colunas: {len(df.columns)}")

df.printSchema()

# Voos por empresa
(
    df.groupBy("nm_empresa")
      .count()
      .orderBy("count", ascending=False)
      .show(10)
)

spark.stop()