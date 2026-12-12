# 🔐 ĐỒ ÁN MÔN HỌC: AN TOÀN MẠNG MÁY TÍNH (NT101.R11)
## Đề tài: Xây dựng ứng dụng minh họa các giải thuật mã hóa PlayFair, RSA, DES & AES
**Thực hiện:** Nhóm 7 - Lớp NT101.R11

Ứng dụng Desktop viết bằng **Python (Tkinter)** minh họa và thực thi 3 nhóm giải thuật mật mã học kinh điển và hiện đại trong môn An toàn mạng máy tính: **Mã hóa cổ điển (PlayFair)**, **Mã hóa bất đối xứng (RSA)** và **Mã hóa đối xứng hiện đại (DES & AES)**.

---

## 👥 Phân công thành viên Nhóm 7

| STT | Họ và Tên | MSSV | Nhiệm vụ phụ trách | File đảm nhận |
| :-: | :--- | :---: | :--- | :--- |
| 1 | **Huỳnh Hoàng Tứ Văn** | `24521977` | Câu 1: Giải thuật **PlayFair** & Khung giao diện chính | `playfair_algo.py`, `playfair_tab.py`, `main.py` |
| 2 | **Lê Nguyễn Phương Vy** | `24522056` | Câu 2: Giải thuật **RSA** (Tạo khóa, Mã hóa, Giải mã) | `rsa_algo.py`, `rsa_tab.py` |
| 3 | **Đặng Huyền Trân** | `24521810` | Câu 3: Giải thuật **DES & AES** & Đóng gói báo cáo | `des_aes_algo.py`, `des_aes_tab.py`, `file_helper.py` |

---

## 🚀 Tính năng chính của ứng dụng

### 1. Câu 1: Mã hóa PlayFair (`Tab 1`)
- Tự động chuẩn hóa chuỗi đầu vào (chuyển chữ in hoa, gộp `I/J`, tách cặp 2 ký tự, tự động chèn ký tự đệm `X` khi cặp trùng nhau hoặc chuỗi lẻ).
- Trực quan hóa **Ma trận khóa 5x5** ngay trên giao diện giúp dễ dàng đối chiếu từng bước.
- Hỗ trợ Mã hóa (Encrypt) và Giải mã (Decrypt) theo 3 quy tắc chuẩn của PlayFair.

### 2. Câu 2: Mã hóa RSA (`Tab 2`)
- **Tạo khóa linh hoạt:** Hỗ trợ cả 2 chế độ **Nhập tay số nguyên tố $p, q$** (kiểm tra tính nguyên tố tự động) và **Sinh khóa ngẫu nhiên**.
- Hiển thị đầy đủ các tham số trung gian phục vụ báo cáo & vấn đáp: $n = p \times q$, $\phi(n) = (p-1)(q-1)$, khóa công khai $(e, n)$ và khóa bí mật $(d, n)$ sử dụng thuật toán **Euclid mở rộng (Extended Euclidean)**.
- Mã hóa và giải mã văn bản sử dụng thuật toán lũy thừa modulo nhanh ($a^b \bmod n$).

### 3. Câu 3: Mã hóa DES & AES (`Tab 3`)
- Hỗ trợ chuyển đổi linh hoạt giữa giải thuật **DES** (khóa 64-bit / 8 bytes) và **AES** (khóa 128 / 192 / 256-bit).
- Hỗ trợ các chế độ mã hóa khối (`ECB`, `CBC`) kèm cơ chế đệm dữ liệu chuẩn **PKCS7 Padding**.
- Xuất kết quả bản mã dưới định dạng **Base64** hoặc **Hex**, hỗ trợ đọc dữ liệu đầu vào và lưu kết quả trực tiếp ra File.

---

## 📂 Cấu trúc thư mục (`ATM_Project`)

```text
ATM_Project/
│
├── main.py                     # Điểm khởi chạy ứng dụng (Main Window - NT101.R11 - Nhóm 7)
├── requirements.txt            # Danh sách thư viện Python cần cài đặt
├── README.md                   # Tài liệu hướng dẫn sử dụng và phân công Nhóm 7
│
├── algorithms/                 # Module xử lý thuật toán lõi (Core Logic)
│   ├── __init__.py
│   ├── playfair_algo.py        # [Câu 1] Xử lý giải thuật PlayFair
│   ├── rsa_algo.py             # [Câu 2] Xử lý giải thuật RSA
│   └── des_aes_algo.py         # [Câu 3] Xử lý giải thuật DES và AES
│
├── ui/                         # Module giao diện người dùng (Tkinter Tabs)
│   ├── __init__.py
│   ├── playfair_tab.py         # [Câu 1] Giao diện Tab PlayFair
│   ├── rsa_tab.py              # [Câu 2] Giao diện Tab RSA
│   └── des_aes_tab.py          # [Câu 3] Giao diện Tab DES & AES
│
└── utils/                      # Các hàm tiện ích dùng chung
    ├── __init__.py
    └── file_helper.py          # Hỗ trợ đọc/ghi file văn bản và copy clipboard
```

---

## ⚙️ Hướng dẫn cài đặt và chạy chương trình

### Yêu cầu hệ thống
- **Python 3.8+** trở lên.

### Các bước cài đặt

**Bước 1:** Clone hoặc tải thư mục dự án về máy:
```bash
git clone https://github.com/huynhhoangtuvan11092006/NT101-DoAn.git
cd NT101-DoAn
```

**Bước 2:** Cài đặt thư viện cần thiết:
```bash
pip install -r requirements.txt
```

**Bước 3:** Khởi chạy ứng dụng:
```bash
python main.py
```

---

## 🛠️ Quy trình làm việc nhóm (Git Workflow - Nhóm 7)

Để tránh xung đột code (conflict) khi 3 thành viên cùng làm việc:
1. Mỗi thành viên chỉ chỉnh sửa trong **2 file** được phân công (`algorithms/<ten_bai>_algo.py` và `ui/<ten_bai>_tab.py`).
2. Kiểm tra kỹ thuật toán độc lập với các bộ test case trên lớp trước khi gắn vào giao diện.
3. Tạo nhánh riêng khi code (`git checkout -b feature/playfair`, `feature/rsa`, `feature/des-aes`) và gộp về nhánh `main` sau khi hoàn thành.

