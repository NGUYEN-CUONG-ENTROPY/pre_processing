# Đồ án Tiền Xử Lý Dữ Liệu — Data Mining and Applications

## 1. Thông tin sinh viên
- **Họ và tên:** Nguyễn Tiến Cường
- **MSSV:** 24127337
- **Jupyter Book (GitHub Pages):** [https://nguyen-cuong-entropy.github.io/pre_processing/](https://nguyen-cuong-entropy.github.io/pre_processing/)
- **Repository:** [https://github.com/NGUYEN-CUONG-ENTROPY/pre_processing](https://github.com/NGUYEN-CUONG-ENTROPY/pre_processing)

---

## 2. Tổng quan đồ án & Tập dữ liệu công khai

Đồ án thực hiện quy trình tiền xử lý dữ liệu có kiểm định thống kê, đánh giá định lượng và chống rò rỉ dữ liệu (*zero-leakage*) trên hai dạng dữ liệu: **Phần (a) — Dữ liệu dạng bảng** và **Phần (b) — Dữ liệu ảnh số**, bao gồm đầy đủ tất cả các mục **`[Nâng cao]`**.

Toàn bộ dữ liệu thô **không** được đẩy lên Git mà được tải tự động từ Hugging Face và lưu bộ đệm cục bộ tại `data/raw/` thông qua `book/utils/data_loader.py` (gọi trực tiếp từ các notebook).

| Phần | Dạng dữ liệu | Tập dữ liệu | Nguồn công khai (Hugging Face) | Quy mô & Đặc điểm chính |
| :--- | :--- | :--- | :--- | :--- |
| **Phần (a)** | Dữ liệu dạng bảng (*Tabular*) | Adult Census Income | [scikit-learn/adult-census-income](https://huggingface.co/datasets/scikit-learn/adult-census-income) | `32,561` bản ghi, `14` thuộc tính (`6` số, `8` phân loại), giá trị thiếu gốc $\ge 5\%$ (`workclass` `5.64%`, `occupation` `5.66%`), thuộc tính high-cardinality (`native.country`: `41` giá trị), nhãn mục tiêu mất cân bằng (`>50K`: `24.08%`). |
| **Phần (b)** | Dữ liệu ảnh số (*Digital Image*) | PlantVillage (New Plant Diseases) | [BrandonFors/Plant-Diseases-PlantVillage-Dataset](https://huggingface.co/datasets/BrandonFors/Plant-Diseases-PlantVillage-Dataset) | Tập con có thể tái lập gồm `6` lớp lá cây, `6,250` ảnh RGB gốc $256 \times 256$ (`6,236` ảnh sau lọc trùng `pHash`), tỉ lệ mất cân bằng lớp `4.50x > 3x` được thiết kế có chủ đích qua hạn mức lấy mẫu theo lớp. |

---

## 3. Cấu trúc repository

```text
pre_processing/
├── .github/workflows/deploy-book.yml      # GitHub Actions tự động build & xuất bản Jupyter Book
├── .specify/                              # Cấu hình & hiến pháp quy trình GitHub Spec Kit (constitution.md)
├── specs/                                 # Hồ sơ đặc tả, kế hoạch & danh sách tác vụ theo Spec Kit (SDD)
│   └── 001-data-preprocessing-book/
│       ├── spec.md                        # Đặc tả yêu cầu (FR-001 -> FR-013) & tiêu chí nghiệm thu
│       ├── plan.md                        # Kế hoạch kỹ thuật, kiến trúc & phương án khắc phục sau rà soát
│       ├── research.md                    # Nghiên cứu lựa chọn tập dữ liệu & phương pháp thống kê
│       ├── data-model.md                  # Cấu trúc dữ liệu & MetricRegistry
│       ├── quickstart.md                  # Hướng dẫn kiểm chứng nhanh đầu-cuối
│       ├── tasks.md                       # Danh sách 26 tác vụ chi tiết (T001 -> T026) theo thứ tự phụ thuộc
│       └── checklists/requirements.md     # Bảng kiểm chất lượng đặc tả
├── README.md                              # Tổng quan, thông tin sinh viên, mô tả dữ liệu, hướng dẫn build
├── requirements.txt                       # Phiên bản cố định của toàn bộ thư viện Python (đa nền tảng)
├── book/                                  # Nguồn của Jupyter Book duy nhất
│   ├── _config.yml                        # Cấu hình Jupyter Book
│   ├── _toc.yml                           # Mục lục cuốn sách
│   ├── index.md                           # Trang mở đầu giới thiệu toàn bộ quá trình
│   ├── 01_EDA_tabular.ipynb               # Phần (a): EDA thống kê bảng (Normality, Correlation, Little's MCAR)
│   ├── 02_preprocessing_tabular.ipynb     # Phần (a): Tiền xử lý bảng, End-to-End Pipeline & [Nâng cao] Imbalance
│   ├── 04_EDA_image.ipynb                 # Phần (b): EDA thống kê ảnh (RGB KDE, Imbalance, pHash, Contrast)
│   ├── 05_preprocessing_image.ipynb       # Phần (b): Tiền xử lý ảnh, 5-fold CV Ablation (6,236 ảnh), [Nâng cao] PCA & Cạnh
│   ├── report.md                          # Chương báo cáo tổng hợp: phân tích so sánh & thảo luận phê bình
│   └── utils/                             # Module phụ trợ tải dữ liệu & kiểm định thống kê
│       ├── __init__.py
│       ├── data_loader.py
│       └── stats_utils.py
└── data/                                  # Thư mục lưu dữ liệu cục bộ (nội dung dữ liệu lớn được gitignore)
    ├── raw/
    └── processed/
```

### Vai trò của công cụ Spec Kit (`.specify/` và `specs/`)

Đồ án áp dụng phương pháp **Specification-Driven Development (SDD)** với công cụ **GitHub Spec Kit (`specify-cli`)** nhằm giải quyết mục tiêu cốt lõi: **buộc người thực hiện hiểu sâu bài toán, thống nhất thiết kế và nắm rõ logic mã nguồn *trước khi* viết bất kỳ dòng code nào (*Understand Before Coding*)**, tránh hoàn toàn kiểu làm việc cảm tính (*"vibe coding"*) hay sinh mã thiếu kiểm soát.

Cụ thể, Spec Kit đóng vai trò như một **hợp đồng kỹ thuật và nguồn chân lý duy nhất (*single source of truth*)** giúp:
* **Hiểu rõ trước khi cài đặt:** Làm rõ toàn bộ yêu cầu, giả định, trường hợp biên (*edge cases*), tiêu chí nghiệm thu và kiến trúc dữ liệu trước khi đụng đến code, đảm bảo người làm làm chủ 100% quyết định thiết kế thay vì để công cụ tự suy đoán.
* **Chống trôi ngữ cảnh & phát hiện lỗi sớm (*Shift Debugging Left*):** Mọi quyết định thống kê và kỹ thuật đều được văn bản hóa trực tiếp trong repository, giúp phát hiện lỗ hổng phương pháp luận ngay từ khâu đặc tả và thuận tiện rà soát, bảo vệ khi vấn đáp.
* **Cấu trúc tài liệu trong repository:**
  * **`.specify/memory/constitution.md`**: Quy định các nguyên tắc kỹ thuật bất biến của đồ án (chuẩn mực thống kê, chống rò rỉ dữ liệu, cấu trúc 3 ô Lý thuyết → Code → Phân tích, lịch sử commit minh bạch).
  * **`specs/001-data-preprocessing-book/`**: Lưu trọn vẹn chu trình từ đặc tả đến nghiệm thu — `spec.md` định nghĩa **cái gì cần làm** (`FR-001`–`FR-013`), `plan.md` / `research.md` / `data-model.md` thiết kế **cách làm**, và `tasks.md` chia nhỏ thành **26 tác vụ độc lập (`T001`–`T026`)** gắn liền với từng commit kiểm chứng.

---

## 4. Hướng dẫn cài đặt môi trường và build Jupyter Book

### Bước 1: Tạo môi trường ảo Python 3.11 và cài đặt thư viện

**Trên Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**Trên Linux / macOS (Bash / Zsh):**
```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Bước 2: Chạy toàn bộ notebook từ đầu đến cuối

Các notebook sẽ tự động tải tập dữ liệu công khai từ Hugging Face vào `data/raw/` và lưu kết quả trung gian vào `data/processed/`.

```bash
jupyter nbconvert --to notebook --execute --inplace book/01_EDA_tabular.ipynb
jupyter nbconvert --to notebook --execute --inplace book/02_preprocessing_tabular.ipynb
jupyter nbconvert --to notebook --execute --inplace book/04_EDA_image.ipynb
jupyter nbconvert --to notebook --execute --inplace book/05_preprocessing_image.ipynb
```

### Bước 3: Build Jupyter Book tĩnh

```bash
jupyter-book build book/
```

Sau khi build thành công, mở tệp `book/_build/html/index.html` trên trình duyệt để xem toàn bộ cuốn sách.
