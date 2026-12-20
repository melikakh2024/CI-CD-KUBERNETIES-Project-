
import requests
import json
import pprint

def ingest_earthquake_data(url, file_path):
    resp = requests.get(url)
    resp.raise_for_status()
    data = resp.json()

    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)
        print(f"Data written to {file_path}")

    return data


def ingest_earthquake_data_from_file(file_path):
    try:
        with open(file_path, "r") as f:
            data = json.load(f)
            print(f"Data read from {file_path} ")
            return data
    except Exception as e:
        print(type(e).__name__)
        print(f"An error occurred: {e}")
        return  None

if __name__ == "__main__":
    url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_week.geojson"
    path="earthquake.json"
    # res,resp1 =ingest_earthquake_data(url)
    res=ingest_earthquake_data(url,path)
    # pprint.pprint(res)
    # print(resp1)
    # print(type(res))
    # resp = requests.get(url)
    # print(type(resp))
    # print(type(resp.json()))
    # pprint.pprint(res)
    # data = ingest_earthquake_data_from_file("earthquake.json")
    # # print(type(data))

