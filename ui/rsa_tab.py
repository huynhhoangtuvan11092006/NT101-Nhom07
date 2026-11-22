import tkinter as tk
from tkinter import ttk, messagebox
from algorithms.rsa_algo import RSACipher


class RSATab(ttk.Frame):
    """
    [Câu 2 - Thành viên 2]
    Giao diện Tab Mã hóa bất đối xứng RSA.
    """

    def __init__(self, parent):
        super().__init__(parent)
        self.rsa = RSACipher()
        self.build_ui()

    def build_ui(self):
        title = ttk.Label(
            self,
            text="CÂU 2: MÃ HÓA BẤT ĐỐI XỨNG RSA",
            font=("Arial", 12, "bold"),
        )
        title.pack(pady=10)

        info = ttk.Label(
            self,
            text="[Khu vực thiết kế giao diện của Thành viên 2: Tạo khóa (p, q, n, phi, e, d), Mã hóa & Giải mã]",
        )
        info.pack(pady=20)
        # TODO: Thành viên 2 thêm các ô nhập p, q, nút Sinh khóa, Mã hóa, Giải mã tại đây

