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

# Các hàm mô hình - Lê Thị Mỹ Lâm
def danh_gia_hoi_quy(y_thuc, y_du_doan):
    """Tính MAE, RMSE (USD) và R² cho dự đoán giá.

    Author: Lê Thị Mỹ Lâm
    """
    from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

    return {
        "MAE (USD)": mean_absolute_error(y_thuc, y_du_doan),
        "RMSE (USD)": mean_squared_error(y_thuc, y_du_doan) ** 0.5,
        "R2": r2_score(y_thuc, y_du_doan)
    }


def danh_gia_phan_cum(X, so_cum, random_state=42):
    """Huấn luyện K-means và trả về inertia, silhouette cho một số cụm.

    X phải được điền thiếu và chuẩn hóa trước khi gọi hàm.
    Author: Lê Thị Mỹ Lâm
    """
    from sklearn.cluster import KMeans
    from sklearn.metrics import silhouette_score

    mo_hinh = KMeans(n_clusters=so_cum, random_state=random_state, n_init=10)
    nhan = mo_hinh.fit_predict(X)
    return {
        "Số cụm": so_cum,
        "Inertia": mo_hinh.inertia_,
        "Silhouette": silhouette_score(X, nhan)
    }



def danh_gia_kiem_dinh_cheo(pipeline, X_train, y_train, so_fold=5, random_state=42):
    """Đánh giá hồi quy bằng K-fold chỉ trên tập huấn luyện.

    Pipeline gồm cả tiền xử lý và mô hình để tránh rò rỉ dữ liệu.
    Trả về bảng điểm từng fold và các chỉ số trung bình, độ lệch chuẩn.
    """
    from sklearn.model_selection import KFold, cross_validate

    cv = KFold(n_splits=so_fold, shuffle=True, random_state=random_state)
    diem = cross_validate(
        pipeline, X_train, y_train,
        cv=cv,
        scoring={
            "mae": "neg_mean_absolute_error",
            "rmse": "neg_root_mean_squared_error",
            "r2": "r2"
        },
        n_jobs=1,
        error_score="raise"
    )

    tung_fold = pd.DataFrame({
        "Fold": range(1, so_fold + 1),
        "MAE (USD)": -diem["test_mae"],
        "RMSE (USD)": -diem["test_rmse"],
        "R2": diem["test_r2"]
    })
    tong_hop = {}
    for chi_so in ["MAE (USD)", "RMSE (USD)", "R2"]:
        tong_hop[f"{chi_so} TB"] = tung_fold[chi_so].mean()
        tong_hop[f"{chi_so} SD"] = tung_fold[chi_so].std(ddof=0)
    return tong_hop, tung_fold
