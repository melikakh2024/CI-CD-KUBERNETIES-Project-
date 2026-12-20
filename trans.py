
from pyspark.sql import SparkSession

import pyspark.sql.functions as sf


# import os
# os.environ["PYSPARK_SUBMIT_ARGS"] = "--conf spark.ui.showConsoleProgress=false pyspark-shell"
def conf():
    spark = (
        SparkSession.builder
            .master("local")
            .appName("Earth")
            .config("spark.driver.extraJavaOptions", "--enable-native-access=ALL-UNNAMED")
            .config("spark.jars.packages" ,"org.postgresql:postgresql:42.7.15")
            .getOrCreate()
    )
    spark.sparkContext.setLogLevel("ERROR")
    return spark


def trans_file(file,spark):


    df = spark.read.json(file , multiLine=True)
    #df.printSchema()
    # df.show()

    df1 = df.select(sf.inline('features'))

    df2 = df1.select(
        df1.geometry.coordinates[0].cast('double').alias('longitude'),
        df1.geometry.coordinates[1].cast('double').alias('latitude'),
        df1.geometry.coordinates[2].cast('double').alias('depth'),
        df1.type.cast('string').alias('type'),
        df1.properties.place.cast('string').alias('place'),
        df1.id.cast('string').alias('id'),
        df1.properties.time.cast('long').alias('time')
    )

    df2=df2.select('*',sf.timestamp_millis('time').alias('timeN'))
    df2.printSchema()
    df2=df2.drop('time')
    #df2.show()

    df2=df2.select([sf.when((sf.col(i)==""), None).otherwise(sf.col(i)).alias(i) if t =='string' else sf.col(i)  for i ,t  in df2.dtypes])

    ## count of null


    df3=df2.select([sf.sum(sf.col(i).isNull().cast('int')).alias(i) for i in df2.columns])
    df3.show()
    df4=df2.dropDuplicates()
    x=df2.count()-df4.count()
    print(x)
    return df2

def save_postgres(df,url,table,mode,properties):
    df.write.jdbc(url,table,mode,properties)


if __name__=='__main__':

    file='earthquake.json'
    s=conf()
    df=trans_file(file,s)
    url = "jdbc:postgresql://host.docker.internal:5433/foodmart"
    table="foodmart"
    mode="overwrite"
    properties={"user":"foodmart" ,"password":"foodmart","driver": "org.postgresql.Driver"}
    save_postgres(df,url,table,mode,properties)


