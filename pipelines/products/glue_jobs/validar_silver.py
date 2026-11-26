
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = (
    SparkSession.builder
    .appName("ValidacionSilver")
    .getOrCreate()
)

df = spark.table("lakehouse.silver.products")

total = df.count()

nulos = df.filter(
    F.col("product_id").isNull()
).count()

precios_invalidos = df.filter(
    F.col("price").isNull() |
    (F.col("price") <= 0)
).count()

duplicados = (
    df.groupBy("product_id")
    .count()
    .filter(F.col("count") > 1)
    .count()
)

print("========== VALIDACION SILVER ==========")
print("Total de productos:", total)
print("IDs nulos:", nulos)
print("Precios invalidos:", precios_invalidos)
print("IDs duplicados:", duplicados)

spark.stop()
