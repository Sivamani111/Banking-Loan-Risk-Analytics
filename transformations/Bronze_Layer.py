from pyspark import pipelines as dp


from pyspark.sql.functions import (
    col,
    current_timestamp
)


SOURCE_PATH = "/Volumes/banking/banking_schema/landing/"




def read_csv(file_name):


    df=(
        spark.readStream
        .format("cloudFiles")
        .option("cloudFiles.format", "csv")
        .option("header", "true")
        .option("cloudFiles.inferColumnTypes", "false")
        .option("pathGlobFilter", file_name)
        .load(SOURCE_PATH)
    )
    return df


def add_bronze_metadata(df):


    bronze_df = (
        df
        .withColumn(
            "ingestion_timestamp",
            current_timestamp()
        )
        .withColumn(
            "source_file_name",
            col("_metadata.file_path")
        )
    )
    return bronze_df

@dp.table(name="bronze_customers")
def bronze_customers():
        df = read_csv("customers.csv")
        return add_bronze_metadata(df)


@dp.table(name="bronze_loans")
def bronze_loans():
    df =  read_csv("loans.csv")
    return add_bronze_metadata(df)
    

@dp.table(name="bronze_repayments")
def bronze_repayments():
    df = read_csv("repayments.csv")
    return add_bronze_metadata(df)
 
@dp.table(name="bronze_collections")
def bronze_collections():
    df = read_csv("collections.csv")
    return add_bronze_metadata(df)
