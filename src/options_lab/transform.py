import sys

from pyspark.sql import SparkSession

SOURCE = "/Volumes/options_lab/raw/landing/"


def main():
    table = sys.argv[1]
    spark = SparkSession.builder.getOrCreate()
    spark.sql(f"CREATE TABLE IF NOT EXISTS {table}")
    spark.sql(f"""
        COPY INTO {table}
        FROM '{SOURCE}'
        FILEFORMAT = PARQUET
        COPY_OPTIONS ('mergeSchema' = 'true')
    """).show(truncate=False)
