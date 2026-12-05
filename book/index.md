# Tiền Xử Lý Dữ Liệu — Data Mining & Applications

**Sinh viên thực hiện:** Nguyễn Tiến Cường  
**Mã số sinh viên (MSSV):** 24127337  
**Học phần:** Khai thác Dữ liệu và Ứng dụng (*Data Mining and Applications*)  

---

## Giới thiệu chung

Tiền xử lý dữ liệu (*Data Preprocessing*) là nền tảng quyết định chất lượng của mọi hệ thống khai thác dữ liệu và học máy. Thay vì tiếp cận như một chuỗi thao tác làm sạch cảm tính, cuốn Jupyter Book này trình bày một quy trình kỹ thuật chặt chẽ dựa trên **kiểm định thống kê**, **so sánh có kiểm soát**, **thiết kế pipeline tái sử dụng**, và **đánh giá tác động định lượng** trên hai dạng dữ liệu đại diện:

1. **Phần (a) — Dữ liệu dạng bảng (*Tabular Data*)**:
   * **Tập dữ liệu:** [Adult Census Income (`scikit-learn/adult-census-income`)](https://huggingface.co/datasets/scikit-learn/adult-census-income) trên Hugging Face (`32,561` bản ghi, `14` thuộc tính hỗn hợp số và phân loại, có giá trị thiếu gốc $\ge 5\%$ ở `workclass` và `occupation`, thuộc tính high-cardinality `native.country` gồm `41` giá trị, và nhãn mục tiêu mất cân bằng).
   * **Nội dung:** Phân tích khám phá thống kê chuyên sâu (kiểm định phân phối chuẩn, tương quan Pearson/Spearman & đa cộng tuyến, ma trận thiếu dữ liệu `missingno`, kiểm định Little's MCAR và phân loại cơ chế thiếu), điền khuyết có kiểm soát (5 chiến lược với 10% MCAR nhân tạo), phát hiện ngoại lai (4 phương pháp + Jaccard + KS test), chuẩn hóa kèm kiểm định Levene, mã hóa biến phân loại nâng cao kèm VIF, lựa chọn & giảm chiều đặc trưng 3 tầng kèm 5-fold CV F1-score, và phần **`[Nâng cao]`** xử lý mất cân bằng lớp (SMOTE, ADASYN, Random Undersampling).

2. **Phần (b) — Dữ liệu ảnh số (*Digital Image Data*)**:
   * **Tập dữ liệu:** [PlantVillage — New Plant Diseases Dataset (`BrandonFors/Plant-Diseases-PlantVillage-Dataset`)](https://huggingface.co/datasets/BrandonFors/Plant-Diseases-PlantVillage-Dataset) trên Hugging Face (tập con có thể tái lập gồm `6` lớp lá cây với `6,250` ảnh màu RGB kích thước gốc $256 \times 256$, tỉ lệ mất cân bằng lớp `4.50x > 3x` được thiết kế có chủ đích qua hạn mức lấy mẫu theo lớp).
   * **Nội dung:** Phân tích thống kê ảnh (histogram & KDE theo từng kênh màu RGB, phân tích mất cân bằng lớp, phát hiện và loại bỏ ảnh trùng/gần trùng bằng perceptual hash `pHash`, phân tích độ sáng & độ tương phản toàn cục), thay đổi kích thước ảnh ($32\times 32$, $64\times 64$, $128\times 128$) đo bằng SSIM/PSNR, so sánh không gian màu (RGB, Grayscale, HSV, LAB) qua PCA 50 thành phần, chuẩn hóa ảnh kèm KS test, tăng cường dữ liệu (*Data Augmentation*) với $\ge 5$ phép biến đổi và trực quan hóa t-SNE, **nghiên cứu loại bỏ (*Ablation Study*)** bằng k-NN và Logistic Regression, cùng 2 phần **`[Nâng cao]`**: phân tích PCA toàn tập (scree plot 90%/95%/99% phương sai, trực quan 2D/3D) và phát hiện cạnh Sobel/Prewitt/Canny kèm kiểm định ANOVA một chiều theo Edge Density.

---

## Cấu trúc cuốn sách

| Chương | Tập tin | Nội dung chính |
| :--- | :--- | :--- |
| **Chương 1** | `01_EDA_tabular.ipynb` | EDA thống kê dữ liệu bảng: phân phối chuẩn, tương quan, đa cộng tuyến và kiểm định Little's MCAR |
| **Chương 2** | `02_preprocessing_tabular.ipynb` | Tiền xử lý dữ liệu bảng, đánh giá định lượng & `[Nâng cao]` xử lý mất cân bằng lớp |
| **Chương 3** | `04_EDA_image.ipynb` | EDA thống kê ảnh số: phân phối pixel RGB, mất cân bằng lớp, pHash và độ tương phản |
| **Chương 4** | `05_preprocessing_image.ipynb` | Tiền xử lý ảnh, Ablation Study, `[Nâng cao]` PCA toàn tập & phát hiện cạnh ANOVA |
| **Chương 5** | `report.md` | Báo cáo tổng hợp, bảng so sánh định lượng, nhận xét phê bình & định hướng thực tế |

---

## Nguyên tắc tái lập (*Reproducibility*)

* Toàn bộ quy trình cố định hạt giống ngẫu nhiên `RANDOM_STATE = 42`.
* Mọi phép biến đổi có giám sát (điền khuyết, chuẩn hóa, Target Encoding, PCA, SMOTE/ADASYN/Random Undersampling) đều được `fit` nghiêm ngặt trên tập huấn luyện / các fold huấn luyện để **ngăn chặn rò rỉ dữ liệu (*data leakage*)**.
* Mọi chỉ số định lượng (`p-value`, `RMSE`, `F1-score`, `SSIM`, `PSNR`, `VIF`, `ANOVA F`) đều được lưu trong biến Python, in rõ trong notebook và tổng hợp lại tại chương Báo cáo.
