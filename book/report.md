# Chương 5: Báo cáo Tổng hợp, Phân tích So sánh & Thảo luận Phê bình

**Sinh viên thực hiện:** Nguyễn Tiến Cường — **MSSV:** 24127337  

Chương báo cáo này tổng hợp toàn bộ bằng chứng thực nghiệm từ Chương 1 đến Chương 4 trên hai dạng dữ liệu (**Dữ liệu dạng bảng — Adult Census Income** và **Dữ liệu ảnh số — PlantVillage**), thực hiện phân tích so sánh định lượng giữa các kỹ thuật, đưa ra nhận xét phê bình chặt chẽ về mặt thống kê và đúc kết kiến trúc pipeline tiền xử lý tối ưu.

---

## 5.1. Tổng hợp & So sánh Định lượng — Phần (a): Dữ liệu Dạng Bảng

### 5.1.1. Chẩn đoán Thống kê EDA (Chương 1)
* **Quy mô & Cấu trúc:** $32{,}561$ bản ghi, $14$ thuộc tính ($6$ số, $8$ phân loại), tỉ lệ nhãn mục tiêu `<=50K` / `>50K` là $75.92\% / 24.08\%$ (mất cân bằng $\approx 3.15:1$).
* **Kiểm định phân phối chuẩn:** Cả **6/6 thuộc tính số** đều bác bỏ giả thuyết phân phối chuẩn ($p \ll 0.001$ ở cả D'Agostino-Pearson $n=32{,}561$ và Shapiro-Wilk $n=5{,}000$). Đặc biệt, `capital.gain` ($\text{skew}=11.95$, $\text{kurtosis}=154.78$) và `capital.loss` ($\text{skew}=4.59$, $\text{kurtosis}=20.37$) có dạng *zero-inflated* cực lệch phải.
* **Tương quan & Đa cộng tuyến:** Không có cặp biến số thuần túy nào có $|r| > 0.9$, nhưng phát hiện **đa cộng tuyến cấu trúc 1-1 hoàn hảo** giữa biến phân loại `education` và biến số `education.num`.
* **Cơ chế thiếu dữ liệu:** Tỉ lệ thiếu trên `workclass` ($5.64\%$), `occupation` ($5.66\%$) và `native.country` ($1.79\%$). **Little's MCAR Test** cho $\chi^2 = 1180.5027$ ($df = 24$, $p \approx 0.0 < 10^{-200}$, $J = 5$ mẫu hình thiếu), **bác bỏ hoàn toàn MCAR**. Kiểm định phụ trợ Mann-Whitney U cho thấy khi thiếu `occupation`, số giờ làm trung bình giảm từ $40.95 \to 31.91$ giờ ($p = 6.06 \times 10^{-187}$) và `education.num` giảm từ $10.13 \to 9.25$ ($p = 6.81 \times 10^{-36}$), khẳng định cơ chế thiếu chủ đạo là **MAR** (kèm yếu tố MNAR nhẹ).

### 5.1.2. Bảng So sánh Các Kỹ thuật Tiền xử lý Dữ liệu Bảng (Chương 2)

#### (1) Điền khuyết có kiểm soát (10% MCAR nhân tạo)

| Chiến lược điền khuyết | RMSE (chuẩn hóa) | MAE (chuẩn hóa) | RMSE quy đổi theo `age` (năm) | Đánh giá |
| :--- | :---: | :---: | :---: | :--- |
| **MICE (`IterativeImputer`)** | **0.9490** | 0.5797 | **13.67** | **Tốt nhất** — tận dụng hồi quy đa biến |
| Mean | 0.9585 | 0.5752 | 13.80 | Ổn định nhưng làm co phương sai |
| Median | 0.9666 | **0.5138** | 13.94 | Tốt theo MAE nhưng RMSE kém Mean/MICE |
| k-NN ($k=10$) | 0.9923 | 0.6049 | 14.23 | Cải thiện dần khi tăng $k$ |
| k-NN ($k=5$) | 1.0407 | 0.6432 | 14.88 | Nhạy nhiễu cục bộ |
| Mode (`most_frequent`) | 1.0566 | 0.5653 | 17.05 | Kém trên biến liên tục lệch |
| k-NN ($k=3$) | 1.1024 | 0.6853 | 15.50 | Phương sai ước lượng cao nhất |

#### (2) Phát hiện Ngoại lai & Tác động Phân phối (n = 10,000)

| Phương pháp | Số ngoại lai | Tỉ lệ (%) | Nhận xét phê bình |
| :--- | :---: | :---: | :--- |
| **IQR** ($1.5 \times \text{IQR}$) | 3,999 | **39.99%** | Thất bại trên biến *zero-inflated* (`capital.gain`/`loss` có $\text{IQR}=0$) |
| **Z-score** ($\lvert z \rvert > 3$) | 820 | 8.20% | Bắt đuôi nặng toàn cục nhưng giả định đối xứng |
| **Isolation Forest** ($c = 0.01 / 0.05 / 0.10$) | 100 / 500 / 1,000 | 1.0% / 5.0% / 10.0% | Linh hoạt, kiểm soát được tỉ lệ loại bỏ |
| **LOF** ($k = 10 / 20 / 50$) | 500 | 5.00% | Nhạy mật độ cục bộ; độ chồng chéo Jaccard thấp với IsoForest |
| **DBSCAN** (`eps=1.35`) | 206 | **2.06%** | Tự phát hiện điểm cô lập mật độ thấp mà không cần ép tỉ lệ |

* **Kiểm định KS sau khi loại ngoại lai bằng `IsoForest (c=0.05)`:** Chỉ có `capital.loss` thay đổi phân phối có ý nghĩa thống kê ($D_{\text{KS}} = 0.0307$, $p = 0.0002$), còn `age`, `fnlwgt`, `education.num`, `hours.per.week` hầu như bất biến ($p > 0.50$). Tuy nhiên, vì `capital.gain`/`capital.loss` cao là **tín hiệu dự báo thu nhập `>50K` thật sự** (không phải lỗi cảm biến), việc xóa ngoại lai mù quáng là phản tác dụng; giải pháp đúng là giữ lại và áp dụng **Quantile Transform** hoặc **Robust Scaling**.

#### (3) Chuẩn hóa & Kiểm định Levene's Test

| Phương pháp chuẩn hóa | Levene $F$ (giữa 6 biến) | Mean Std | Tỉ số phương sai giữa 2 lớp (`<=50K` vs `>50K`) |
| :--- | :---: | :---: | :---: |
| Min-Max | 11,948.52 | 0.1204 | 39.61x |
| Z-score | 4,068.99 | 1.0000 | 39.61x |
| Robust Scaling | **672.46** | 1298.86 | 39.61x |
| **Quantile (Uniform)** | 7,528.27 | 0.2670 | **2.15x** |
| **Quantile (Normal)** | **789.06** | 1.2945 | **2.56x** |

* **Nhận xét:** Các phép chuẩn hóa tuyến tính (`Min-Max`, `Z-score`, `Robust`) **không thể** triệt tiêu sự bất đồng nhất phương sai giữa 2 lớp (giữ nguyên $39.61\times$ do đuôi `capital.gain`), trong khi **Quantile Transform (Normal/Uniform)** nén mạnh tỉ số phương sai giữa 2 lớp xuống chỉ còn **$2.15\times$–$2.56\times$** và đưa phân phối về dạng đối xứng chuẩn hóa.

#### (4) Mã hóa Biến Phân loại, VIF & Lựa chọn Đặc trưng

| Phương pháp mã hóa | Tổng số chiều | PCA Top-10 Var (%) | Median VIF | Số biến $\text{VIF}>10$ | 5-fold CV F1 (LR) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| One-Hot (`drop='first'`) | 96 | 21.26% | 2.957 | **23** ($\max \to \infty$) | **0.6668** |
| **Target Encoding (5-fold CV)** | **14** | **89.77%** | **1.184** | 2 | **0.6617** |
| Binary Encoding | 36 | 55.80% | 1.665 | 2 | 0.6494 |
| Frequency Encoding | 14 | 84.75% | 1.103 | 0 | 0.6165 |
| Ordinal Encoding | 14 | 82.22% | 1.087 | 0 | 0.5663 |

* **Nhận xét phê bình:** One-Hot bùng nổ lên $96$ chiều và sinh ra **$23$ cột có $\text{VIF} > 10$** (trong đó $\max \text{VIF} \to \infty$ do `education` cộng tuyến tuyệt đối với `education.num`). **Target Encoding 5-fold CV** gần như giữ nguyên hiệu năng phân loại của One-Hot ($0.6617$ vs $0.6668$) nhưng **giảm $6.8\times$ số chiều** ($96 \to 14$). Khi kết hợp loại bỏ cột dư thừa `education` và chọn lọc đặc trưng bằng **Mutual Information ($k = 10$)**, hiệu năng **5-fold CV F1 tăng lên `0.6856`** (RFECV chọn tối ưu $k = 11$).

#### (5) `[Nâng cao]` Xử lý Mất cân bằng Lớp (Đánh giá trên Tập Test giữ nguyên)

| Chiến lược tái cân bằng | Số mẫu Train | Precision (`>50K`) | Recall (`>50K`) | **F1-macro** | AUC-ROC |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Baseline (No Resampling) | 26,048 (24.1%) | **0.7854** | 0.6046 | **0.7987** | **0.9158** |
| **SMOTE** | 39,550 (50.0%) | 0.6086 | **0.7825** (+17.8 pp) | 0.7825 | 0.9094 |
| ADASYN | 39,259 (49.6%) | 0.5729 | **0.8246** (+22.0 pp) | 0.7707 | 0.9066 |
| Random Undersampling | 12,546 (50.0%) | 0.5777 | **0.8508** (+24.6 pp) | 0.7780 | 0.9147 |

* **Kết luận:** Trong nhóm tái cân bằng, **SMOTE** đạt **F1-macro cao nhất (`0.7825`)** và tăng vọt Recall lớp thiểu số $+17.8\%$ so với Baseline (`0.6046 -> 0.7825`), trong khi **Random Undersampling** đạt Recall cực đại (`0.8508`) và giữ AUC-ROC sát Baseline (`0.9147`). Quan trọng hơn cả, toàn bộ Target Encoding, StandardScaler và resampling đều được `fit` nghiêm ngặt **chỉ trên tập Train sau khi chia**, triệt tiêu $100\%$ rò rỉ dữ liệu.

---

## 5.2. Tổng hợp & So sánh Định lượng — Phần (b): Dữ liệu Ảnh số

### 5.2.1. Chẩn đoán Thống kê Ảnh (Chương 3)
* **Quy mô & Mất cân bằng:** $6{,}250$ ảnh màu RGB ($256 \times 256$) thuộc $6$ lớp lá cây PlantVillage; tỉ lệ mất cân bằng lớp là **$4.50\times$** (`1,800` ảnh `Tomato_Yellow_Leaf_Curl_Virus` vs `400` ảnh `Apple_scab`), **vượt ngưỡng cảnh báo $3\times$**.
* **Phân phối pixel theo kênh:** Kênh **Green** có cường độ trung bình cao nhất ($\mu_G = 118.28$, $\sigma_G = 42.26$), tiếp đến là **Red** ($\mu_R = 112.56$, $\sigma_R = 46.56$) và **Blue** ($\mu_B = 99.54$, $\sigma_B = 50.02$).
* **Khử trùng lặp bằng `pHash`:** Phát hiện **$4$ ảnh trùng chính xác ($d_H = 0$)** và **$10$ ảnh gần trùng ($1 \le d_H \le 4$)** — tổng cộng loại bỏ **$14$ ảnh (`0.224%`)**, giữ lại **$6{,}236$ ảnh sạch độc lập** trước khi chia tập train/test.
* **Độ sáng & Tương phản:** Khác biệt rõ theo lớp (`Potato_Early_blight` có độ sáng $137.04$ và tương phản $47.64$ cao nhất; `Tomato_Bacterial_spot` tối nhất $104.91$ và tương phản $33.44$).

### 5.2.2. Kết quả Tiền xử lý Ảnh, Ablation Study & `[Nâng cao]` (Chương 4)

#### (1) Đánh giá Resize (SSIM & PSNR) và Không gian Màu (PCA $k=50$)

**Bảng A — Chất lượng ảnh theo kích thước Resize:**

| Kích thước Resize | Số chiều RGB | SSIM (Mean ± Std) | PSNR (dB) |
| :--- | :---: | :---: | :---: |
| $32 \times 32$ | 3,072 | $0.4917 \pm 0.1979$ | 25.18 |
| **64 × 64 (Chọn)** | **12,288** | **0.6065 ± 0.1960** | **27.25** |
| $128 \times 128$ | 49,152 | $0.7600 \pm 0.1548$ | 29.97 |

**Bảng B — Phương sai giải thích PCA ($k = 50$) theo Không gian Màu ($64 \times 64$):**

| Không gian màu | Số chiều gốc | PCA $k = 50$ Var (%) |
| :--- | :---: | :---: |
| Grayscale | 4,096 | **79.69%** |
| RGB | 12,288 | 77.38% |
| **CIE LAB (Chọn)** | **12,288** | **75.55%** |
| HSV | 12,288 | 70.63% |

* **Nhận xét phê bình:** Một phát hiện rất quan trọng là **tỉ lệ phương sai PCA cao nhất (Grayscale `79.69%`) KHÔNG đồng nghĩa với khả năng phân loại tốt nhất!** Grayscale có tỉ lệ phương sai nén cao chỉ vì đã bỏ mất 2 kênh màu ($3\times$ ít chiều hơn), nhưng lại đánh mất hoàn toàn sắc tố vàng/nâu phân biệt bệnh lá.

#### (2) Nghiên cứu Loại bỏ (*Ablation Study*) — Bằng chứng Định lượng

| Giai đoạn Pipeline | LR Accuracy | LR **F1-macro** | k-NN Accuracy | k-NN **F1-macro** | Mức thay đổi nổi bật |
| :--- | :---: | :---: | :---: | :---: | :--- |
| 0. Baseline ($32\times 32$ Gray, raw) | 0.6028 | 0.5546 | 0.5528 | 0.5100 | Mốc cơ sở |
| 1. + Resize $64\times 64$ (Gray) | 0.5750 | 0.5251 | 0.5472 | 0.5136 | Tăng độ phân giải đơn thuần không giúp ảnh xám |
| **2. + Color Space (CIE LAB)** | **0.7583** | **0.7500** | **0.6806** | **0.6097** | **Bước nhảy lớn nhất (+19.5 pp LR F1-macro)** |
| **3. + Per-channel Z-score** | **0.7889** | **0.7914** | **0.7500** | **0.7029** | **Cải thiện mạnh cả 2 mô hình (+9.3 pp k-NN F1)** |
| **4. + Data Augmentation (Train)** | **0.8083** | **0.7962** | 0.7361 | 0.6959 | **LR đạt đỉnh 80.83% (+20.6 pp so với Baseline)** |

* **Nhận xét phê bình sâu sắc:**
  1. **Tại sao Stage 1 ($64\times 64$ Gray) lại thấp hơn Stage 0 ($32\times 32$ Gray) ở Logistic Regression?** Vì khi tăng gấp $4\times$ số pixel nhưng vẫn giữ ảnh xám chưa chuẩn hóa và chiếu xuống cố định 80 thành phần PCA, nhiễu nền tần số cao chiếm tỷ trọng lớn hơn trong không gian PCA.
  2. **Tại sao Stage 4 (Data Augmentation) tăng mạnh Logistic Regression (`78.89% -> 80.83%`) nhưng giảm nhẹ k-NN (`75.00% -> 73.61%`)?** Vì k-NN dựa trên khoảng cách Euclid trực tiếp theo từng tọa độ pixel/PCA; khi ảnh huấn luyện bị xoay $\pm 25^\circ$ hoặc cắt dịch chuyển, khoảng cách Euclid bị kéo giãn làm láng giềng gần nhất kém chính xác hơn, trong khi **Logistic Regression** học siêu phẳng phân tách toàn cục nên hưởng lợi từ việc biên quyết định được điều chuẩn tốt hơn.

#### (3) `[Nâng cao]` PCA Toàn tập & Phát hiện Cạnh ANOVA

* **PCA Toàn tập (toàn bộ $6{,}236$ ảnh sạch, $3{,}072$ chiều CIE LAB $32\times 32\times 3$):** Chỉ cần **$199$ thành phần** ($6.5\%$ số chiều) để giữ **$90\%$ phương sai**, **$425$ thành phần** cho **$95\%$**, và **$1{,}187$ thành phần** cho **$99\%$**.
* **Phát hiện cạnh & Kiểm định ANOVA một chiều theo Edge Density:**

| Toán tử & Siêu tham số | Mean Edge Density | **ANOVA $F$** | $p$-value | Effect size ($\eta^2$) | Kết luận |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Canny `(100, 200)`** | 0.1139 | **138.53** | $< 10^{-100}$ | **0.2786** | **Phân tách lớp tốt nhất** |
| Canny `(50, 150)` | 0.1563 | 134.83 | $< 10^{-100}$ | 0.2731 | Rất mạnh |
| Prewitt (`thr=0.10`) | 0.1224 | 133.93 | $< 10^{-100}$ | 0.2718 | Rất mạnh |
| Prewitt (`thr=0.05`) | 0.2753 | 125.64 | $< 10^{-100}$ | 0.2594 | Mạnh |
| Sobel (`ksize=3, thr=40`) | 0.4431 | 98.67 | $< 10^{-100}$ | 0.2157 | Đáng kể |
| Sobel (`ksize=5, thr=120`) | 0.8544 | 66.67 | $< 10^{-100}$ | 0.1567 | Nhạy nhiễu nhất |

* **Kết luận:** Riêng đặc trưng đơn giản **Edge Density (Canny `100, 200`)** đã giải thích tới **$27.86\%$ phương sai giữa 6 lớp bệnh** ($\eta^2 = 0.2786, F = 138.53, p \ll 0.001$), chứng minh thông tin cạnh cục bộ mang tính phân biệt lớp rõ rệt.

---

## 5.3. Tổng kết Liên miền (*Cross-Modality Synthesis*) & Khuyến nghị Thực tiễn

| Khía cạnh kỹ thuật | Dữ liệu Dạng Bảng (Adult Census) | Dữ liệu Ảnh số (PlantVillage) | Bài học chung về Tiền xử lý |
| :--- | :--- | :--- | :--- |
| **Rủi ro Rò rỉ Dữ liệu (*Leakage*)** | Target Encoding toàn tập & SMOTE trước khi chia Train/Test | Ảnh trùng/gần trùng (`pHash`) xuất hiện ở cả Train và Test; Per-channel Z-score fit trên toàn tập | Mọi bước lọc trùng phải làm **trước khi chia**; mọi tham số học từ dữ liệu & resampling phải **fit riêng trên tập Train** |
| **Cạm bẫy Thống kê** | IQR gắn nhãn $39.99\%$ ngoại lai trên biến *zero-inflated*; One-Hot sinh $\text{VIF} \to \infty$ | Grayscale đạt PCA variance cao nhất (`79.69%`) nhưng Accuracy thấp nhất (`57.5%`) | Không bao giờ tin một chỉ số đơn lẻ; luôn đối chiếu thống kê mô tả với hiệu năng mô hình đích |
| **Bước mang lại cải thiện lớn nhất** | Out-of-fold Target Encoding + Mutual Information ($k=10$) + SMOTE | Chuyển không gian màu **CIE LAB** (+19.5 pp F1) + **Per-channel Z-score** (+4.1 pp F1) | Chọn đúng **biểu diễn đặc trưng** (*representation*) luôn tác động mạnh hơn việc tinh chỉnh siêu tham số mô hình |
| **Pipeline khuyến nghị cuối cùng** | `Drop(education)` $\to$ `MICE` $\to$ `Quantile/Standard` $\to$ `CV Target Encoding` $\to$ `MI Top-10` $\to$ `SMOTE (Train only)` | `pHash Dedup` $\to$ `Resize 64x64` $\to$ `CIE LAB` $\to$ `Per-channel Z-score (Train fit)` $\to$ `Augmentation (Train only)` + `Canny Edge features` | Thiết kế pipeline dạng mô-đun có thể tái sử dụng, kiểm chứng từng bước qua Ablation Study |
