# Báo cáo Thực nghiệm Giải thuật Sắp xếp

Dự án này thực hiện benchmark và so sánh hiệu năng của các thuật toán sắp xếp phổ biến trên nhiều loại dữ liệu khác nhau.

## 📋 Mục tiêu
So sánh thời gian thực thi của các thuật toán sau:
1.  **QuickSort** (Cài đặt đệ quy bằng Python thuần)
2.  **HeapSort** (Cài đặt bằng Python thuần)
3.  **MergeSort** (Cài đặt đệ quy bằng Python thuần)
4.  **NumPy Sort** (Thư viện chuẩn được tối ưu hóa)

Trên các tập dữ liệu:
*   Số thực (Float): Tăng dần, Giảm dần, Ngẫu nhiên.
*   Số nguyên (Int): Ngẫu nhiên (5 tập mẫu).
*   Kích thước dữ liệu: **1,000,000 phần tử**.

## 🚀 Cài đặt và Chạy

### Yêu cầu
*   Python 3.x
*   Thư viện: `numpy`, `matplotlib`

```bash
pip install numpy matplotlib
```

### Hướng dẫn chạy
1.  **Chạy Benchmark:**
    Script này sẽ sinh dữ liệu và chạy đo thời gian.
    ```bash
    python benchmark.py
    ```

2.  **Tạo Biểu đồ và Báo cáo:**
    Script này sẽ chạy lại benchmark (để lấy dữ liệu thực tế mới nhất) và vẽ các biểu đồ so sánh.
    ```bash
    python generate_charts_images.py
    ```
    Kết quả sẽ xuất ra các file ảnh:
    *   `table.png`: Bảng số liệu chi tiết.
    *   `chart_comparison.png`: Biểu đồ so sánh từng tập dữ liệu.
    *   `chart_average.png`: Biểu đồ thời gian trung bình.

## 📊 Kết quả Thực nghiệm

Dưới đây là tóm tắt kết quả đo đạc (đơn vị: mili giây - ms):

### Bảng số liệu
*(Chạy script để xem ảnh `table.png` chi tiết)*

### Biểu đồ so sánh
*(Chạy script để xem ảnh `chart_comparison.png`)*

## 💡 Nhận xét và Kết luận

Dựa trên kết quả thực nghiệm, chúng tôi rút ra các kết luận sau:

### 1. Hiệu năng vượt trội của NumPy
*   **Thời gian:** Chỉ mất từ **50ms - 140ms**.
*   **So sánh:** Nhanh gấp **30 đến 60 lần** so với các thuật toán tự cài đặt bằng Python thuần.
*   **Lý do:** NumPy được tối ưu hóa cực tốt ở tầng thấp (viết bằng C/C++), tận dụng tối đa cache CPU và vector hóa, trong khi Python thuần chịu chi phí thông dịch (interpreter overhead) lớn.

### 2. Đối với nhóm thuật toán tự cài đặt (Python Pure)
Trong môi trường Python thuần, thứ hạng hiệu năng như sau:

*   **QuickSort (Nhanh nhất):**
    *   Đạt hiệu năng tốt nhất, đặc biệt ấn tượng trên dữ liệu đã sắp xếp (Sorted/Reverse Sorted) với thời gian chỉ **~1.9s**.
    *   Với dữ liệu ngẫu nhiên (Random), thời gian tăng lên **~3.7s - 4.1s**, nhưng vẫn là thuật toán nhanh nhất trong nhóm này.

*   **MergeSort (Ổn định nhất):**
    *   Phong độ rất ổn định, thời gian thực thi ít biến động giữa các loại dữ liệu khác nhau (từ **3.0s** đến **4.3s**).
    *   Sự ổn định này rất quý giá trong các hệ thống cần dự đoán trước thời gian phản hồi (predictable latency).

*   **HeapSort (Chậm nhất):**
    *   Luôn về cuối trong mọi bài test với thời gian từ **5.3s** đến **7.7s**.
    *   Mặc dù cùng độ phức tạp $O(N \log N)$, nhưng HeapSort có "hệ số hằng số" lớn và khả năng tận dụng cache bộ nhớ kém hơn so với QuickSort và MergeSort.

### 3. Kết luận
*   **Thực tế:** Luôn ưu tiên sử dụng **NumPy (`np.sort`)** hoặc hàm chuẩn của Python (`sorted()`) cho các bài toán thực tế để đạt hiệu năng tối đa.
*   **Lý thuyết:** **QuickSort** là lựa chọn "đa dụng" tốt cho tốc độ, trong khi **MergeSort** là lựa chọn an toàn cho sự ổn định.
