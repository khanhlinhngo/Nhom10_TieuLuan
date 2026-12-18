# Phân tích giá bán và phân khúc ô tô đã qua sử dụng tại Hoa Kỳ

**Học phần:** Cấu trúc và Cơ sở dữ liệu  
**Nhóm:** 10  
**Chuyên ngành:** Công nghệ Marketing  
**Trường:** Đại học Kinh tế Thành phố Hồ Chí Minh (UEH)

---

## 1. Giới thiệu đề tài

**Tên đề tài:** Phân tích các yếu tố liên quan đến giá bán
ô tô đã qua sử dụng và phân khúc sản phẩm nhằm hỗ trợ
chiến lược định giá và Product Marketing tại Hoa Kỳ.

Dự án ứng dụng Python trong quy trình thu thập, làm sạch,
tích hợp, trực quan hóa dữ liệu và xây dựng mô hình học máy
nhằm hỗ trợ doanh nghiệp đưa ra quyết định định giá và
quản trị danh mục sản phẩm.

## 2. Mục tiêu nghiên cứu

- Phân tích sự khác biệt về giá giữa các nhóm phương tiện.
- Đánh giá mối liên hệ giữa năm đời xe, số dặm đã di chuyển
  và giá bán.
- Phân tích mối liên hệ giữa đặc điểm kỹ thuật và giá bán.
- Xây dựng và đánh giá mô hình dự đoán giá bán ô tô.
- Phân cụm sản phẩm và đề xuất định hướng Product Marketing.

## 3. Thành viên và phân công

| Thành viên | Nội dung phụ trách |
|---|---|
| Ngô Khánh Linh | Thu thập dữ liệu, EDA và trực quan hóa |
| Nguyễn Thuỳ Linh | Làm sạch, tích hợp và chuẩn bị dữ liệu |
| Lê Thị Mỹ Lâm | Xây dựng và đánh giá mô hình học máy |

## 4. Nguồn dữ liệu

| Nguồn | Phương thức thu thập | Quy mô |
|---|---|---|
| [US Cars Dataset – Kaggle](https://www.kaggle.com/datasets/doaaalsenani/usa-cers-dataset) | Tải trực tiếp CSV | 2.499 dòng × 13 cột |
| [NHTSA vPIC API](https://vpic.nhtsa.dot.gov/api/) | Gọi API bằng Python | 2.494 dòng × 12 cột |

- Ngày thu thập: 14/12/2026.
- Khóa kết hợp dữ liệu: VIN.
- Dữ liệu sau xử lý: 2.446 dòng và 17 cột.
- Biến mục tiêu: `price` (USD).

Dữ liệu được sử dụng phục vụ mục đích học tập và nghiên cứu.
Năm đời xe không phản ánh thời điểm giao dịch thực tế.

## 5. Cấu trúc dự án

```text
Nhom10_TieuLuan/
├── data/
│   ├── raw/                    # Dữ liệu gốc
│   └── processed/              # Dữ liệu sau xử lý
├── figures/                    # Biểu đồ phân tích
├── 01_thu_thap.ipynb           # Thu thập dữ liệu
├── 02_lam_sach.ipynb           # Làm sạch và tích hợp
├── 03_eda_truc_quan.ipynb      # EDA và trực quan hóa
├── 04_mo_hinh.ipynb            # Mô hình học máy
├── utils.py                    # Các hàm dùng chung
├── requirements.txt            # Thư viện và phiên bản
├── .gitignore
└── README.md
```

Thư mục `data/` được cung cấp riêng trong bộ hồ sơ
nộp bài của nhóm và không được lưu trực tiếp trên GitHub.

## 6. Công cụ và thư viện

- Python 3.12
- PyCharm
- Jupyter Notebook
- Git và GitHub

| Thư viện | Mục đích sử dụng |
|---|---|
| Pandas | Xử lý và tổng hợp dữ liệu |
| NumPy | Tính toán số học |
| Requests | Thu thập dữ liệu API |
| Matplotlib | Trực quan hóa dữ liệu |
| Seaborn | Trực quan hóa thống kê |
| Plotly | Trực quan hóa tương tác |
| Kaleido | Xuất biểu đồ Plotly |
| Scikit-learn | Xây dựng và đánh giá mô hình học máy |

## 7. Hướng dẫn chạy dự án

### 7.1. Clone repository

```bash
git clone https://github.com/khanhlinhngo/Nhom10_TieuLuan.git
cd Nhom10_TieuLuan
```

### 7.2. Cài đặt thư viện

Tạo và kích hoạt môi trường ảo Python, sau đó chạy:

```bash
python -m pip install -r requirements.txt
```

### 7.3. Chuẩn bị dữ liệu

Đặt các tệp dữ liệu gốc vào đúng thư mục:

```text
data/raw/
├── USA_cars_datasets.csv
├── nhtsa_vehicle_data_20261214.csv
└── nhtsa_20261214/
```

Thư mục `nhtsa_20261214/` chứa dữ liệu JSON theo từng lô,
giúp hạn chế việc gọi lại API khi chạy notebook.

### 7.4. Thứ tự thực thi

Chọn môi trường Python đã cài đặt thư viện làm kernel
và thực hiện Restart & Run All theo thứ tự:

| Thứ tự | Notebook | Kết quả |
|---|---|---|
| 01 | `01_thu_thap.ipynb` | Dữ liệu thô từ hai nguồn |
| 02 | `02_lam_sach.ipynb` | Dữ liệu sạch và nhật ký xử lý |
| 03 | `03_eda_truc_quan.ipynb` | Thống kê mô tả và biểu đồ |
| 04 | `04_mo_hinh.ipynb` | Kết quả hồi quy và phân cụm |

Notebook 01 cần kết nối Internet để thực hiện các bước
kiểm thử API.

## 8. Phương pháp phân tích

### Phân tích khám phá dữ liệu (EDA)

- Thống kê mô tả.
- Phân tích phân phối và so sánh giữa các nhóm.
- Phân tích tương quan Pearson và Spearman.
- Trực quan hóa dữ liệu tĩnh và tương tác.

### Học máy (Machine Learning)

**Hồi quy dự đoán giá:**

- Linear Regression.
- Random Forest Regressor.
- Chỉ số đánh giá: MAE, RMSE và R².

**Phân cụm sản phẩm:**

- K-means Clustering.
- Phương pháp lựa chọn số cụm: Elbow và Silhouette Score.

## 9. Kết quả đầu ra

- Bộ dữ liệu đã làm sạch và tích hợp.
- Nhật ký làm sạch và báo cáo chất lượng dữ liệu.
- 14 biểu đồ phân tích, bao gồm biểu đồ tương tác.
- Bảng so sánh hiệu quả các mô hình hồi quy.
- Bảng đánh giá mức độ quan trọng của biến.
- Bảng mô tả đặc điểm các cụm sản phẩm.

---

Dự án được thực hiện trong khuôn khổ tiểu luận kết thúc
học phần Cấu trúc và Cơ sở dữ liệu - UEH.