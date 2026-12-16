import requests
import pandas as pd


# Hàm 1 - Ngô Khánh Linh
def fetch_vehicle_data(cars):
    """Thu thập thông tin xe từ NHTSA Batch API."""

    vin_list = []

    for index, row in cars.iterrows():
        vin_list.append(row["vin"] + "," + str(row["year"]))

    vin_data = ";".join(vin_list)

    url = "https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVINValuesBatch/"

    params = {
        "format": "json",
        "data": vin_data
    }

    response = requests.post(url, data=params, timeout=60)

    response.raise_for_status()

    return response.json()


# Hàm 2 - Ngô Khánh Linh
def extract_vehicle_info(data, columns):
    """Trích xuất các biến cần thiết từ dữ liệu JSON."""

    df_api = pd.DataFrame(data["Results"])

    return df_api[columns].copy()