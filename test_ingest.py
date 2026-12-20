



import requests
from unittest.mock import patch
from Ingest import ingest_earthquake_data
import json
import pytest

def test_ingest_earthquake_data(tmp_path):
    with patch('Ingest.requests.get')  as mock1:

        resp=mock1.return_value

        resp.json.return_value={
                                "magnitude": 4.5,
                                "location": "Vienna, Austria",
                                "depth": 10.5,
                                "status": "reviewed"
                            }
        file=tmp_path/'test.json'
        result= ingest_earthquake_data("https://example.com/earthquakes",file)


    assert result["status"]=="reviewed"
    assert result=={
                                "magnitude": 4.5,
                                "location": "Vienna, Austria",
                                "depth": 10.5,
                                "status": "reviewed"
                            }
    with open(file,'r') as f2:
        assert json.load(f2)==result

def test_connection(tmp_path):

    with patch('Ingest.requests.get')  as mock1:

        resp=mock1.return_value
        resp.raise_for_status.side_effect=requests.exceptions.HTTPError
        file=tmp_path/'test.json'
        with pytest.raises(requests.exceptions.HTTPError) as excinfo:
            result= ingest_earthquake_data("https://example.com/earthquakes",file)


