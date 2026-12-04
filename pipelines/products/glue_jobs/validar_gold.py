
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = (
    SparkSession.builder
    .appName("ValidacionGold")
    .getOrCreate()
)

gold = spark.table(
    "lakehouse.gold.products_by_category"
)

total = gold.count()

categorias = gold.select(
    "category"
).distinct().count()

duplicados = (
    gold.groupBy("category")
    .count()
    .filter(F.col("count") > 1)
    .count()
)

conteos_invalidos = gold.filter(
    F.col("product_count").isNull() |
    (F.col("product_count") <= 0)
).count()

print("========== VALIDACION GOLD ==========")
print("Total de filas:", total)
print("Categorias distintas:", categorias)
print("Categorias duplicadas:", duplicados)
print("Conteos invalidos:", conteos_invalidos)

spark.stop()
