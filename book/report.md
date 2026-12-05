# Chương 5: Báo cáo Tổng hợp, Phân tích So sánh & Thảo luận Phê bình

**Sinh viên thực hiện:** Nguyễn Tiến Cường — **MSSV:** 24127337  

Chương báo cáo này tổng hợp toàn bộ bằng chứng thực nghiệm từ Chương 1 đến Chương 4 trên hai dạng dữ liệu (**Dữ liệu dạng bảng — Adult Census Income** và **Dữ liệu ảnh số — PlantVillage**), thực hiện phân tích so sánh định lượng giữa các kỹ thuật, thảo luận trung thực các giới hạn thống kê và đúc kết kiến trúc pipeline tiền xử lý có thể tái lập.

---

## 5.1. Tổng hợp & So sánh Định lượng — Phần (a): Dữ liệu Dạng Bảng

### 5.1.1. Chẩn đoán Thống kê EDA (Chương 1)
* **Quy mô & Cấu trúc:** `32,561` bản ghi, `14` thuộc tính (`6` số, `8` phân loại), tỉ lệ nhãn mục tiêu `<=50K` / `>50K` là `75.92%` / `24.08%` (mất cân bằng $\approx 3.15:1$).
* **Kiểm định phân phối chuẩn:** Cả **6/6 thuộc tính số** đều **bác bỏ $H_0$ ở mức $\alpha = 0.05$** ($p \ll 0.001$ ở cả D'Agostino-Pearson $n=32,561$ và Shapiro-Wilk $n=5,000$). Đặc biệt, `capital.gain` ($\text{skew}=11.95$, $\text{kurtosis}=154.78$) và `capital.loss` ($\text{skew}=4.59$, $\text{kurtosis}=20.37$) có dạng *zero-inflated* cực lệch phải.
* **Tương quan & Đa cộng tuyến:** Không có cặp biến số thuần túy nào có $\lvert r \rvert > 0.9$ ($\max \lvert r \rvert \approx 0.15$), nhưng phát hiện **đa cộng tuyến cấu trúc 1-1 hoàn hảo** giữa biến phân loại `education` và biến số `education.num`.
* **Cơ chế thiếu dữ liệu:** Giá trị thiếu gốc chỉ nằm ở 3 cột phân loại: `workclass` (`5.64%`), `occupation` (`5.66%`) và `native.country` (`1.79%`); 6 cột số không bị thiếu (`0%`). Phiên bản mở rộng của **Little's MCAR Test** (kiểm định trung bình 6 biến số theo các mẫu hình thiếu phân loại) cho $\chi^2 = 1180.5027$ ($df = 24$, $\log_{10}(p) \approx -233.3$, tính qua `chi2.sf`), **bác bỏ $H_0$ (MCAR) ở mức $\alpha = 0.05$**. Kiểm định phụ trợ Mann-Whitney U cho thấy khi thiếu `occupation`, `hours.per.week` trung bình giảm từ `40.95` xuống `31.91` giờ ($p = 6.06 \times 10^{-187}$) và `education.num` giảm từ `10.13` xuống `9.25` ($p = 6.81 \times 10^{-36}$). Bằng chứng này **gợi ý và phù hợp với cơ chế MAR**; tuy nhiên về mặt thống kê, bác bỏ MCAR không thể chứng minh tuyệt đối MAR thay vì MNAR vì yếu tố MNAR không thể kiểm định trực tiếp chỉ từ dữ liệu quan sát được.

### 5.1.2. Bảng So sánh Các Kỹ thuật Tiền xử lý Dữ liệu Bảng (Chương 2)

#### (1) Điền khuyết có kiểm soát (10% MCAR nhân tạo trên 6 biến số)

| Chiến lược điền khuyết | RMSE (chuẩn hóa) | MAE (chuẩn hóa) | RMSE quy đổi theo `age` (năm) | Đánh giá |
| :--- | :---: | :---: | :---: | :--- |
| **MICE (`IterativeImputer`)** | **0.9490** | 0.5797 | **13.67** | Thấp nhất nhưng biên độ hơn Mean rất nhỏ (`0.01`) |
| Mean | 0.9585 | 0.5752 | 13.80 | Gần tương đương MICE do tương quan số yếu ($\max \lvert r \rvert \approx 0.15$) |
| Median | 0.9666 | **0.5138** | 13.94 | Tốt nhất theo MAE |
| k-NN ($k=10$) | 0.9923 | 0.6049 | 14.23 | Cải thiện dần khi tăng $k$ |
| k-NN ($k=5$) | 1.0407 | 0.6432 | 14.88 | Nhạy nhiễu cục bộ |
| Mode (`most_frequent`) | 1.0566 | 0.5653 | 17.05 | Cao thứ hai do mode lệch xa trung bình |
| **k-NN ($k=3$)** | **1.1024** | 0.6853 | 15.50 | **RMSE cao nhất** do phương sai cục bộ lớn |

* **Lưu ý phê bình:** Vì 6 biến số gốc tương quan rất yếu ($\max \lvert r \rvert \approx 0.15$), ngay cả Mean cũng đã cho RMSE $\approx 0.96$ (`age` RMSE `13.80` so với độ lệch chuẩn gốc $\approx 13.6$ năm), nên ưu thế `0.01` của MICE trên một mặt nạ MCAR đơn lẻ có ý nghĩa thực tiễn khiêm tốn. Ngoài ra, trên tập Adult gốc không có ô thiếu ở biến số nên MICE chỉ đóng vai trò thí nghiệm chuẩn hóa; thiếu thực tế nằm ở biến phân loại và được điền mode fit riêng trên tập Train trong pipeline end-to-end.

#### (2) Phát hiện Ngoại lai & Tác động Phân phối ($n = 10,000$)

| Phương pháp | Số ngoại lai | Tỉ lệ (%) | Nhận xét phê bình |
| :--- | :---: | :---: | :--- |
| **IQR** ($1.5 \times \text{IQR}$) | 3,999 | **39.99%** | Thất bại trên biến *zero-inflated* (`capital.gain`/`loss` có $\text{IQR}=0$) |
| **Z-score** ($\lvert z \rvert > 3$) | 820 | 8.20% | Bắt đuôi nặng toàn cục nhưng giả định đối xứng |
| **Isolation Forest** ($c = 0.01 / 0.05 / 0.10$) | 100 / 500 / 1,000 | 1.0% / 5.0% / 10.0% | Linh hoạt, kiểm soát được tỉ lệ loại bỏ |
| **LOF** ($k = 10 / 20 / 50$) | 500 | 5.00% | Nhạy mật độ cục bộ; độ chồng chéo Jaccard thấp với IsoForest |
| **DBSCAN** (`eps=1.35`) | 206 | **2.06%** | Tự phát hiện điểm cô lập mật độ thấp mà không cần ép tỉ lệ |

* **Lưu ý thống kê về kiểm định KS sau loại ngoại lai (`IsoForest c=0.05`):** So sánh tập gốc với tập con sau loại bỏ vi phạm giả định 2 mẫu độc lập; đồng thời KS kém nhạy với đuôi nặng trên biến *zero-inflated* (`capital.gain` giảm một nửa trung bình từ `1,042.5 -> 527.4` và giảm `68%` độ lệch chuẩn nhưng $p_{\text{KS}} = 0.89$). Vì `capital.gain` cao là tín hiệu dự báo thu nhập `>50K` thật sự, ta giữ nguyên dữ liệu và dùng **Quantile Transform** thay vì xóa ngoại lai.

#### (3) Chuẩn hóa & Kiểm định Levene's Test

| Phương pháp chuẩn hóa | Levene $F$ (giữa 6 biến) | Mean Std | Tỉ số phương sai giữa 2 lớp (`<=50K` vs `>50K`) |
| :--- | :---: | :---: | :---: |
| Min-Max | 11,948.52 | 0.1204 | 39.61x |
| Z-score | 4,068.99 | 1.0000 | 39.61x |
| Robust Scaling | 672.46 | 1,298.86 | 39.61x |
| **Quantile (Uniform)** | 7,528.27 | 0.2670 | **2.15x** |
| **Quantile (Normal)** | 789.06 | 1.2945 | **2.56x** |

* **Nhận xét phê bình:** Cả 3 phép chuẩn hóa tuyến tính đều giữ nguyên tỉ số `39.61x` là **đương nhiên về mặt toán học** (nhân hằng số không làm đổi tỉ số phương sai giữa các lớp); và Levene $F$ thấp của Robust Scaling không có nghĩa nó đồng nhất phương sai tốt khi độ lệch chuẩn trung bình lên tới `1,298.9`. Chỉ **Quantile Transform** (phi tuyến) mới thực sự nén tỉ số phương sai giữa 2 lớp xuống `2.15x`–`2.56x`.

#### (4) Mã hóa Biến Phân loại, VIF & Lựa chọn Đặc trưng

| Phương pháp mã hóa | Tổng số chiều | Median VIF | Số biến $\text{VIF}>10$ | 5-fold CV F1 (LR, $n=8,000$) |
| :--- | :---: | :---: | :---: | :---: |
| One-Hot (`drop='first'`) | 96 | 2.957 | **23** ($\max \to \infty$) | **0.6668** |
| **Target Encoding (5-fold CV)** | **14** | **1.184** | 2 | **0.6617** |
| Binary Encoding | 36 | 1.665 | 2 | 0.6494 |
| Frequency Encoding | 14 | 1.103 | 0 | 0.6165 |
| Ordinal Encoding | 14 | 1.087 | 0 | 0.5663 |

* **Nhận xét phê bình:** One-Hot sinh ra `96` cột với `23` cột có $\text{VIF} > 10$ ($\max \text{VIF} \to \infty$ do `education` cộng tuyến với `education.num`). **Target Encoding 5-fold CV** giữ nguyên hiệu năng phân loại (`0.6617` vs `0.6668`) với số chiều nhỏ hơn $6.8\times$. Ở bước lựa chọn đặc trưng (xếp hạng **nghiêm ngặt trong từng fold CV** để tránh selection leakage trên $n=12,000$ với Random Forest), **Mutual Information ($k = 9$)** đạt `5-fold CV F1 = 0.6895` (lưu ý không so trực tiếp con số RF này với mốc LR `0.6617` ở bảng mã hóa vì khác mô hình và cỡ mẫu).

#### (5) `[Nâng cao]` Xử lý Mất cân bằng Lớp & Kiểm chứng End-to-End Pipeline (Tập Test giữ nguyên 20%)

| Chiến lược (toàn bộ Mode / Encoding / Scaler / Resampling chỉ `fit` trên Train) | Số mẫu Train | Precision (`>50K`) | Recall (`>50K`) | **F1-macro** | AUC-ROC |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Baseline (No Resampling, 13 features) | 26,048 (24.1%) | **0.7854** | 0.6046 | **0.7987** | **0.9158** |
| SMOTE (13 features, StandardScaler) | 39,550 (50.0%) | 0.6086 | 0.7825 (+17.8 pp) | 0.7825 | 0.9094 |
| ADASYN (13 features, StandardScaler) | 39,259 (49.6%) | 0.5729 | 0.8246 (+22.0 pp) | 0.7707 | 0.9066 |
| Random Undersampling (13 features) | 12,546 (50.0%) | 0.5777 | **0.8508** (+24.6 pp) | 0.7780 | 0.9147 |
| **End-to-End Pipeline (`Quantile + MI Top-10 + SMOTE`)** | 39,550 (50.0%) | **0.6372** | **0.7596** (+15.5 pp) | **0.7915** | **0.9096** |

* **Kết luận:** Khi chạy trọn gói **End-to-End Pipeline khuyến nghị** (`Drop(education) -> Train-fit Mode -> Train-fit Quantile(Normal) -> Train-fit TargetEncoding -> Train-fit MI Top-10 -> Train-only SMOTE`), mô hình đạt **F1-macro cao nhất trong mọi chiến lược tái cân bằng (`0.7915`)**, cải thiện Precision thêm `+2.9 pp` so với SMOTE đơn lẻ (`0.6086 -> 0.6372`) trong khi giảm từ `13` xuống `10` đặc trưng và tăng Recall thêm `+15.5 pp` so với Baseline.

---

## 5.2. Tổng hợp & So sánh Định lượng — Phần (b): Dữ liệu Ảnh số

### 5.2.1. Chẩn đoán Thống kê Ảnh (Chương 3)
* **Quy mô & Mất cân bằng:** `6,250` ảnh màu RGB ($256 \times 256$) thuộc `6` lớp lá cây PlantVillage; tỉ lệ mất cân bằng lớp là **`4.50x`** (`1,800` ảnh `Tomato_Yellow_Leaf_Curl_Virus` vs `400` ảnh `Apple_scab`), **được thiết kế có chủ đích qua hạn mức lấy mẫu** nhằm vượt ngưỡng `3x` để kiểm thử các bước xử lý mất cân bằng.
* **Phân phối pixel theo kênh:** Kênh **Green** cao nhất ($\mu_G = 118.28$, $\sigma_G = 42.26$), tiếp đến là **Red** ($\mu_R = 112.56$, $\sigma_R = 46.56$) và **Blue** ($\mu_B = 99.54$, $\sigma_B = 50.02$).
* **Khử trùng lặp bằng `pHash`:** Phát hiện `4` ảnh trùng chính xác ($d_H = 0$) và `10` ảnh gần trùng ($1 \le d_H \le 4$) — loại bỏ `14` ảnh (`0.224%`), giữ lại **`6,236` ảnh sau khi lọc trùng** trước khi chia tập train/test (lưu ý `pHash` không bất biến xoay/lật nên chỉ bắt bản sao trùng hoặc gần trùng khung hình).
* **Độ sáng & Tương phản:** Khác biệt rõ theo lớp (`Potato_Early_blight` sáng nhất `137.04` và tương phản cao nhất `47.64`; `Tomato_Bacterial_spot` tối nhất `104.91` và tương phản thấp nhất `33.44`).

### 5.2.2. Kết quả Tiền xử lý Ảnh, Ablation Study 5-fold CV & `[Nâng cao]` (Chương 4)

#### (1) Đánh giá Resize (SSIM & PSNR) và Không gian Màu (PCA $k=50$)

**Bảng A — Chất lượng ảnh theo kích thước Resize:**

| Kích thước Resize | Số chiều RGB | SSIM (Mean ± Std) | PSNR (dB) |
| :--- | :---: | :---: | :---: |
| $32 \times 32$ | 3,072 | $0.4917 \pm 0.1979$ | 25.18 |
| **64 × 64 (Chọn theo chi phí tính toán)** | **12,288** | **0.6065 ± 0.1960** | **27.25** |
| $128 \times 128$ | 49,152 | $0.7600 \pm 0.1548$ | 29.97 |

* **Lưu ý:** Mức tăng SSIM/PSNR từ `64 -> 128` (`+0.154`, `+2.72 dB`) lớn hơn `32 -> 64` (`+0.115`, `+2.07 dB`) nên không có điểm khuỷu (*elbow*); kích thước `64 × 64` được chọn vì giảm $4\times$ số chiều so với `128 × 128`, đủ gọn để chạy 5-fold CV trên toàn bộ `6,236` ảnh.

**Bảng B — Phương sai giải thích PCA ($k = 50$) theo Không gian Màu ($64 \times 64$):**

| Không gian màu | Số chiều gốc | PCA $k = 50$ Var (%) |
| :--- | :---: | :---: |
| Grayscale | 4,096 | **79.69%** |
| RGB | 12,288 | 77.38% |
| CIE LAB | 12,288 | 75.55% |
| HSV | 12,288 | 70.63% |

#### (2) Nghiên cứu Loại bỏ (*Ablation Study*) — 5-fold Stratified CV trên Toàn bộ 6,236 Ảnh (`mean ± std`)

| Giai đoạn Pipeline (toàn bộ PCA & Z-score `fit` riêng trên từng fold Train) | LR Accuracy | LR **F1-macro** | k-NN Accuracy | k-NN **F1-macro** |
| :--- | :---: | :---: | :---: | :---: |
| 0. Baseline ($32 \times 32$ Gray, raw) | 0.6235 ± 0.0111 | 0.5736 ± 0.0094 | 0.6644 ± 0.0117 | 0.6395 ± 0.0086 |
| 1. + Resize $64 \times 64$ (Gray) | 0.6259 ± 0.0076 | 0.5729 ± 0.0063 | 0.6584 ± 0.0115 | 0.6336 ± 0.0090 |
| 2a. + Color Space: **RGB** ($64 \times 64$) | 0.8242 ± 0.0067 | 0.8101 ± 0.0072 | 0.7893 ± 0.0117 | 0.7591 ± 0.0116 |
| **2b. + Color Space: HSV ($64 \times 64$)** | **0.8598 ± 0.0067** | **0.8564 ± 0.0062** | **0.8825 ± 0.0043** | **0.8772 ± 0.0080** |
| 2c. + Color Space: **CIE LAB** ($64 \times 64$) | 0.8257 ± 0.0054 | 0.8216 ± 0.0075 | 0.7750 ± 0.0109 | 0.7530 ± 0.0142 |
| **3. + CIE LAB + Per-channel Z-score** | **0.8549 ± 0.0062** | **0.8570 ± 0.0066** | **0.8499 ± 0.0106** | **0.8343 ± 0.0089** |
| 4. + Data Augmentation (Train fold only) | 0.8334 ± 0.0097 | 0.8260 ± 0.0094 | 0.8507 ± 0.0087 | 0.8323 ± 0.0104 |

* **Nhận xét phê bình sâu sắc từ 5-fold CV toàn tập:**
  1. **Nghịch lý PCA vs. Phân loại:** Trong khi **Grayscale** có phương sai PCA $k=50$ cao nhất (`79.69%`) lại cho phân loại thấp nhất (`57.3%` LR F1), thì **HSV** có phương sai PCA $k=50$ thấp nhất (`70.63%`) lại đạt **hiệu năng phân loại thô cao nhất** (`85.98%` LR Acc, `88.25%` k-NN Acc, `0.8772` k-NN F1-macro) nhờ tách biệt trực tiếp sắc màu (*Hue/Saturation*) của vết bệnh khỏi cường độ sáng.
  2. **Tác động của Per-channel Z-score trên CIE LAB:** Chuẩn hóa theo từng kênh nâng mạnh CIE LAB (`LR F1: 0.8216 -> 0.8570`, `k-NN F1: 0.7530 -> 0.8343`, `+8.1 pp`), đưa LR lên ngang bằng mức tốt nhất của HSV (`0.8570` vs `0.8564`).
  3. **Giới hạn của Data Augmentation hình học với mô hình tuyến tính PCA:** Xoay $\pm 25^\circ$ và cắt dịch chuyển làm giảm nhẹ `LR` (`85.49% -> 83.34%`) và giữ nguyên `k-NN` (`85.07%`) vì biểu diễn phẳng PCA-80 không bất biến xoay; Data Augmentation hình học chỉ phát huy tối đa sức mạnh với kiến trúc bất biến không gian như CNN.

#### (3) `[Nâng cao]` PCA Toàn tập & Phát hiện Cạnh ANOVA

* **PCA Toàn tập (toàn bộ `6,236` ảnh sau lọc trùng, `3,072` chiều CIE LAB $32 \times 32 \times 3$):** Cần **`199` thành phần** (`6.5%`) để giữ **`90%` phương sai**, **`425` thành phần** (`13.8%`) cho **`95%`**, và **`1,187` thành phần** (`38.6%`) cho **`99%`**.
* **Phát hiện cạnh & Kiểm định ANOVA một chiều theo Edge Density (ngưỡng cố định đã hiệu chỉnh):**

| Toán tử & Siêu tham số | Mean Edge Density | **ANOVA $F$** | $\log_{10}(p)$ (chính xác) | Effect size ($\eta^2$) | Kết luận ($\alpha=0.05$) |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Canny `(100, 200)`** | 0.1139 | **138.53** | **-123.7** | **0.2786** | **Phân tách tốt nhất** |
| Canny `(50, 150)` | 0.1563 | 134.83 | -120.8 | 0.2731 | Rất mạnh |
| Prewitt (`thr=0.10`) | 0.1224 | 133.93 | -120.1 | 0.2718 | Rất mạnh |
| Prewitt (`thr=0.05`) | 0.2753 | 125.64 | -113.5 | 0.2594 | Mạnh |
| Sobel (`ksize=3, thr=40`) | 0.4431 | 98.67 | -91.3 | 0.2157 | Đáng kể |
| Sobel (`ksize=5, thr=550`) | 0.4123 | 92.82 | -86.4 | 0.2055 | Đáng kể (sau hiệu chỉnh ngưỡng) |

* **Kết luận & Giới hạn:** Cả 6 cấu hình đều bác bỏ $H_0$ ở mức $\alpha = 0.05$, với **Canny `(100, 200)`** giải thích `27.86%` phương sai mật độ cạnh giữa 6 lớp ($\log_{10}(p) = -123.7$). Tuy nhiên, ở độ phân giải $64 \times 64$, mật độ cạnh phản ánh đồng thời **hình thái/đường viền loài cây** (4/6 lớp là cà chua, 2 lớp còn lại là khoai tây và táo) và kết cấu vết bệnh, nên thông tin cạnh đóng vai trò đặc trưng bổ trợ cho không gian màu (HSV / CIE LAB).

---

## 5.3. Tổng kết Liên miền (*Cross-Modality Synthesis*) & Khuyến nghị Thực tiễn

| Khía cạnh kỹ thuật | Dữ liệu Dạng Bảng (Adult Census) | Dữ liệu Ảnh số (PlantVillage) | Bài học chung về Tiền xử lý |
| :--- | :--- | :--- | :--- |
| **Rủi ro Rò rỉ Dữ liệu (*Leakage*)** | Điền khuyết mode, Target Encoding, chọn lọc đặc trưng & SMOTE trước khi chia Train/Test | Ảnh trùng (`pHash`) nằm ở cả Train và Test; PCA & Per-channel Z-score fit toàn tập | Lọc trùng thực hiện **trước khi chia**; mọi tham số học từ dữ liệu, chọn đặc trưng & resampling phải **fit riêng trong từng fold Train** |
| **Cạm bẫy Thống kê** | IQR gắn nhãn `39.99%` trên biến *zero-inflated*; KS bỏ lọt suy giảm đuôi nặng; tỉ số phương sai bất biến dưới chuẩn hóa tuyến tính | Grayscale đạt PCA variance cao nhất (`79.69%`) nhưng F1 thấp nhất; HSV có PCA variance thấp nhất (`70.63%`) nhưng phân loại cao nhất | Không bao giờ suy diễn hiệu năng mô hình đích từ một chỉ số mô tả đơn lẻ; luôn kiểm chứng bằng CV trên toàn tập |
| **Bước mang lại cải thiện lớn nhất** | End-to-End `Quantile + CV Target Encoding + MI Top-10 + SMOTE` (`F1-macro = 0.7915`, Recall `+15.5 pp`) | Chuyển không gian màu **HSV** (`k-NN 88.25%`) hoặc **CIE LAB + Per-channel Z-score** (`LR F1 0.8570`, `+28.3 pp` so với Grayscale) | Chọn đúng **biểu diễn đặc trưng** (*representation*) và chuẩn hóa phù hợp tác động lớn hơn nhiều so với tinh chỉnh siêu tham số |
| **Pipeline khuyến nghị cuối cùng** | `Drop(education)` $\to$ `Train-fit Mode` $\to$ `Train-fit Quantile(Normal)` $\to$ `Train-fit TargetEncoding` $\to$ `Train-fit MI Top-10` $\to$ `Train-only SMOTE` | `pHash Dedup` $\to$ `Resize 64x64` $\to$ `HSV` (cho k-NN) hoặc `CIE LAB + Per-channel Z-score` (cho LR) + `Canny Edge features` | Thiết kế pipeline có thể tái lập, kiểm chứng chặt chẽ bằng 5-fold CV và đánh giá end-to-end |
