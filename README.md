# Đồ án Tiền Xử Lý Dữ Liệu — Data Mining and Applications

## 1. Thông tin sinh viên
- **Họ và tên:** Nguyễn Tiến Cường
- **MSSV:** 24127337
- **Jupyter Book (GitHub Pages):** `https://nguyen-cuong-entropy.github.io/pre_processing/` *(cập nhật sau khi bật GitHub Pages)*
- **Repository:** [https://github.com/NGUYEN-CUONG-ENTROPY/pre_processing](https://github.com/NGUYEN-CUONG-ENTROPY/pre_processing)

---

## 2. Mô tả tập dữ liệu & Liên kết tài nguyên ngoài

Toàn bộ dữ liệu thô **không** được đẩy lên repository Git mà được tải và lưu bộ đệm tự động tại `data/raw/` thông qua mã nguồn trong `book/utils/data_loader.py` (gọi trực tiếp từ các notebook).

| Phần | Dạng dữ liệu | Tập dữ liệu | Nguồn công khai (Hugging Face) | Quy mô & Đặc điểm chính |
| :--- | :--- | :--- | :--- | :--- |
| **Phần (a)** | Dữ liệu dạng bảng (*Tabular*) | Adult Census Income | [scikit-learn/adult-census-income](https://huggingface.co/datasets/scikit-learn/adult-census-income) | `32.561` bản ghi, `14` thuộc tính (`6` số, `8` phân loại), giá trị thiếu tự nhiên $\ge 5\%$ (`workclass` 5.64%, `occupation` 5.66%), thuộc tính high-cardinality (`native.country`: 41 giá trị), nhãn mất cân bằng (`>50K` ~24.1%). |
| **Phần (b)** | Dữ liệu ảnh số (*Digital Image*) | PlantVillage (New Plant Diseases) | [BrandonFors/Plant-Diseases-PlantVillage-Dataset](https://huggingface.co/datasets/BrandonFors/Plant-Diseases-PlantVillage-Dataset) | Tập con tái sản xuất gồm `6` lớp lá cây, `6.250` ảnh RGB kích thước gốc $256 \times 256$, tỉ lệ mất cân bằng lớp tự nhiên $4.5\times$ (`> 3x`). |

---

## 3. Cấu trúc repository

```text
pre_processing/
├── README.md                              # Tổng quan, thông tin sinh viên, mô tả dữ liệu, hướng dẫn build
├── requirements.txt                       # Phiên bản cố định của toàn bộ thư viện Python
├── book/                                  # Nguồn của Jupyter Book duy nhất
│   ├── _config.yml                        # Cấu hình Jupyter Book
│   ├── _toc.yml                           # Mục lục cuốn sách
│   ├── index.md                           # Trang mở đầu giới thiệu toàn bộ quá trình
│   ├── 01_EDA_tabular.ipynb               # Phần (a): EDA thống kê dữ liệu bảng
│   ├── 02_preprocessing_tabular.ipynb     # Phần (a): Tiền xử lý dữ liệu bảng + [Nâng cao] Imbalance
│   ├── 04_EDA_image.ipynb                 # Phần (b): EDA thống kê ảnh số
│   ├── 05_preprocessing_image.ipynb       # Phần (b): Tiền xử lý ảnh + Ablation + [Nâng cao] PCA & Cạnh
│   ├── report.md                          # Các chương báo cáo: phân tích so sánh và thảo luận kết quả
│   └── utils/                             # Module phụ trợ tải dữ liệu & kiểm định thống kê
│       ├── __init__.py
│       ├── data_loader.py
│       └── stats_utils.py
└── data/                                  # Thư mục lưu dữ liệu cục bộ (nội dung dữ liệu lớn được gitignore)
    ├── raw/
    └── processed/
```

---

## 4. Hướng dẫn cài đặt môi trường và build Jupyter Book

### Bước 1: Tạo môi trường ảo Python 3.11 và cài đặt thư viện

```powershell
# Tạo môi trường ảo Python 3.11
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Cài đặt đầy đủ thư viện theo đúng phiên bản
pip install -r requirements.txt
```

### Bước 2: Chạy toàn bộ notebook từ đầu đến cuối

Các notebook sẽ tự động tải tập dữ liệu công khai từ Hugging Face vào `data/raw/` và lưu kết quả trung gian vào `data/processed/`.

```powershell
jupyter nbconvert --to notebook --execute --inplace book/01_EDA_tabular.ipynb
jupyter nbconvert --to notebook --execute --inplace book/02_preprocessing_tabular.ipynb
jupyter nbconvert --to notebook --execute --inplace book/04_EDA_image.ipynb
jupyter nbconvert --to notebook --execute --inplace book/05_preprocessing_image.ipynb
```

### Bước 3: Build Jupyter Book tĩnh

```powershell
jupyter-book build book/
```

Sau khi build thành công, mở tệp `book/_build/html/index.html` trên trình duyệt để xem toàn bộ cuốn sách.

### Bước 4: Xuất bản lên GitHub Pages

Repository đã tích hợp sẵn GitHub Actions workflow tại `.github/workflows/deploy-book.yml`:
1. Push nhánh `main` lên GitHub.
2. Vào **Settings → Pages → Build and deployment → Source**, chọn **GitHub Actions**.
3. Workflow sẽ tự động build `book/` và xuất bản lên GitHub Pages sau mỗi lần push.
