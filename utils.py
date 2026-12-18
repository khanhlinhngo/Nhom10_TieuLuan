import requests
import pandas as pd
import time



# Hàm 1 - Ngô Khánh Linh
def fetch_vehicle_data(cars, max_retries=3):
    """
    Thu thập thông tin xe từ NHTSA Batch API.
    Thử lại khi xảy ra lỗi kết nối hoặc lỗi máy chủ.

    Author: Ngô Khánh Linh
    """

    vin_list = []

    for index, row in cars.iterrows():
        vin_list.append(row["vin"] + "," + str(row["year"]))

    vin_data = ";".join(vin_list)

    url = "https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVINValuesBatch/"

    params = {
        "format": "json",
        "data": vin_data
    }

    # Thử gửi yêu cầu tối đa 3 lần theo mặc định
    for attempt in range(max_retries):

        try:
            response = requests.post(
                url, data=params, timeout=60
            )

            response.raise_for_status()

            return response.json()

        except requests.exceptions.RequestException as e:

            print(f"Lần gọi {attempt + 1} gặp lỗi: {e}")

            status = (
                e.response.status_code
                if e.response is not None else None
            )

            # Dừng nếu lỗi yêu cầu không thể khắc phục bằng retry
            if status is not None and 400 <= status < 500 and status != 429:
                raise

            # Dừng nếu đã hết số lần thử
            if attempt == max_retries - 1:
                raise

            # Chờ trước khi thử lại
            time.sleep(10)




# Hàm 2 - Ngô Khánh Linh
def extract_vehicle_info(data, columns):
    """
    Trích xuất các biến cần thiết từ dữ liệu JSON
    và chuyển đổi thành Pandas DataFrame.

    Author: Ngô Khánh Linh
    """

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
    Author: Nguyễn Thuỳ Linh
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


# Hàm ghi nhật kí làm sạch - Nguyễn Thuỳ Linh

def log_cleaning_step(
    log, step, action, reason, before, after):
    """
    Ghi nhận thông tin của một bước làm sạch dữ liệu.

    Parameters
    ----------
    log : list
        Danh sách lưu nhật ký làm sạch.
    step : str
        Mã bước xử lý.
    action : str
        Thao tác được thực hiện.
    reason : str
        Lý do lựa chọn thao tác.
    before : pandas.DataFrame
        Dữ liệu trước khi xử lý.
    after : pandas.DataFrame
        Dữ liệu sau khi xử lý.

    Returns
    -------
    None
        Bổ sung trực tiếp kết quả vào danh sách log.

    Author: Nguyễn Thuỳ Linh
    """

    log.append({
        "step": step,
        "action": action,
        "reason": reason,
        "rows_before": before.shape[0],
        "rows_after": after.shape[0],
        "rows_removed": (
            before.shape[0] - after.shape[0]
        ),
        "columns_before": before.shape[1],
        "columns_after": after.shape[1]
    })