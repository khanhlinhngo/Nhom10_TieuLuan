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


# Hàm làm sạch và chuẩn bị dữ liệu - Nguyễn Thuỳ Linh

def assess_data_quality(df):
    """
    Đánh giá chất lượng dữ liệu theo từng cột.

    Parameters
    ----------
    df : pandas.DataFrame
        Bảng dữ liệu cần kiểm tra.

    Returns
    -------
    pandas.DataFrame
        Bảng tổng hợp kiểu dữ liệu, số lượng giá trị thiếu, tỷ lệ thiếu và số giá trị duy nhất.
    """

    quality_report = pd.DataFrame({
        "data_type": df.dtypes.astype(str),
        "missing_count": df.isna().sum(),
        "missing_percent": (
            df.isna().mean() * 100
        ).round(2),
        "unique_count": df.nunique()
    })

    quality_report.index.name = "column"

    return quality_report

