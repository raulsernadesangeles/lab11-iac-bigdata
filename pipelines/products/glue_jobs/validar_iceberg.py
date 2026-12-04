
from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("ValidacionIceberg")
    .getOrCreate()
)

print("========== VALIDACION ICEBERG ==========")

# Verificar lectura de Silver
silver = spark.table("lakehouse.silver.products")
print("Tabla Silver: LECTURA CORRECTA")
print("Registros Silver:", silver.count())

# Verificar lectura de Gold
gold = spark.table("lakehouse.gold.products_by_category")
print("Tabla Gold: LECTURA CORRECTA")
print("Registros Gold:", gold.count())

print("========== VALIDACION COMPLETADA ==========")

spark.stop()
