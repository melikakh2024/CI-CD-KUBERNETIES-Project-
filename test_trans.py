
from unittest.mock import Mock, patch
from trans import save_postgres,conf,trans_file
from pyspark.sql import SparkSession
import json
import pytest


def test_conf():
    spark_test=conf()
    assert spark_test.sparkContext.master=="local"
    assert spark_test.sparkContext.appName=="Earth"

@pytest.fixture
def create_spark():
    spark=SparkSession.builder.getOrCreate()
    return spark



data={"type":"FeatureCollection",
    "metadata":{"generated":1797688600000,
    "url":"https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_week.geojson",
    "title":"USGS All Earthquakes, Past Week","status":200,"api":"2.8.2","count":1965},
    "features":[{"type":"Feature",
                "properties":{"mag":1,"place":"19 km NNE of Indio, CA","time":1797687424320,"updated":1797687632340,
                 "tz":None,"url":"https://earthquake.usgs.gov/earthquakes/eventpage/ci41592296",
                 "detail":"https://earthquake.usgs.gov/earthquakes/feed/v1.0/detail/ci41592296.geojson",
                 "felt":None,"cdi":None,"mmi":None,"alert":None,"status":"automatic","tsunami":0,"sig":15,
                 "net":"ci","code":"41592296","ids":",ci41592296,","sources":",ci,","types":",nearby-cities,origin,phase-data,",
                 "nst":42,"dmin":0.0348,"rms":0.16,"gap":39,"magType":"ml","type":"earthquake","title":"M 1.0 - 19 km NNE of Indio, CA"},
                "geometry":{"type":"Point","coordinates":[-116.16817,33.89083,5.63]},"id":"ci41592296"}]}




def test_trans(tmp_path,create_spark):
    file = tmp_path / 'data.json'
    with open(file,'w') as f:
        json.dump(data,f)
    df=trans_file(str(file),create_spark)
    df1=df.collect()
    assert len(df1)==1
    assert df1[0].longitude== -116.16817




def test_sql():

    df=Mock()
    url="fake_u"
    table="fake_t"
    mode="fake_m"
    properties="fake_p"

    save_postgres(df,url,table,mode,properties)

    df.write.jdbc.assert_called_once_with(url,table,mode,properties)

