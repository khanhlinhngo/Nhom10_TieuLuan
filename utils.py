import requests
import pandas as pd


# Hàm 1 - Ngô Khánh Linh
def fetch_bls_data(series_ids, start_year, end_year):
    """Thu thập dữ liệu giá nhiên liệu từ BLS API."""

    url = "https://api.bls.gov/publicAPI/v1/timeseries/data/"

    params = {
        "seriesid": series_ids,
        "startyear": str(start_year),
        "endyear": str(end_year)
    }

    response = requests.post(url, json=params, timeout=60)

    response.raise_for_status()

    data = response.json()

    if data["status"] != "REQUEST_SUCCEEDED":
        raise RuntimeError(data["message"])

    return data


# Hàm 2 - Ngô Khánh Linh
def extract_bls_data(data, series_map):
    """Trích xuất dữ liệu giá nhiên liệu từ JSON."""

    records = []

    for series in data["Results"]["series"]:
        for item in series["data"]:

            if item["period"] in [
                f"M{i:02d}" for i in range(1, 13)
            ]:

                records.append({
                    "year": int(item["year"]),
                    "month": int(item["period"][1:]),
                    "fuel_type": series_map[series["seriesID"]],
                    "fuel_price": item["value"]
                })

    df = pd.DataFrame(
        records,
        columns=["year", "month", "fuel_type", "fuel_price"]
    )

    df["fuel_price"] = pd.to_numeric(
        df["fuel_price"], errors="coerce"
    )
    return df