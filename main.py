import tkinter as tk
from tkinter import ttk
from ui.playfair_tab import PlayFairTab
from ui.rsa_tab import RSATab
from ui.des_aes_tab import DesAesTab


class CryptoApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Đồ Án An Toàn Mạng Máy Tính (NT101.R11) - Nhóm 7")
        self.geometry("960x660")

        # Tiêu đề chung của ứng dụng
        header = ttk.Label(
            self,
            text="ỨNG DỤNG MÃ HÓA PLAYFAIR, RSA, DES & AES - NHÓM 7 (NT101.R11)",
            font=("Arial", 13, "bold"),
        )
        header.pack(pady=(10, 5))

        # Tạo thanh điều hướng Tab (Notebook)
        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Khởi tạo 3 Tab tương ứng với 3 câu của 3 thành viên
        tab1 = PlayFairTab(notebook)
        tab2 = RSATab(notebook)
        tab3 = DesAesTab(notebook)

        notebook.add(tab1, text="1. Mã hóa PlayFair")
        notebook.add(tab2, text="2. Mã hóa RSA")
        notebook.add(tab3, text="3. Mã hóa DES & AES")


if __name__ == "__main__":
    app = CryptoApp()
    app.mainloop()

