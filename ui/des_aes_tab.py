import tkinter as tk
from tkinter import ttk, messagebox
from algorithms.des_aes_algo import DesAesCipher


class DesAesTab(ttk.Frame):
    """
    [Câu 3 - Thành viên 3]
    Giao diện Tab Mã hóa đối xứng DES & AES.
    """

    def __init__(self, parent):
        super().__init__(parent)
        self.build_ui()

    def build_ui(self):
        title = ttk.Label(
            self,
            text="CÂU 3: MÃ HÓA ĐỐI XỨNG DES & AES",
            font=("Arial", 12, "bold"),
        )
        title.pack(pady=10)

        info = ttk.Label(
            self,
            text="[Khu vực thiết kế giao diện của Thành viên 3: Chọn DES/AES, Nhập Key, Chọn Mode, Mã hóa & Giải mã]",
        )
        info.pack(pady=20)
        # TODO: Thành viên 3 thêm RadioButton chọn DES/AES, ô nhập Key, Input/Output tại đây

