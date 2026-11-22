import tkinter as tk
from tkinter import ttk, messagebox
from algorithms.playfair_algo import PlayFairCipher


class PlayFairTab(ttk.Frame):
    """
    [Câu 1 - Thành viên 1]
    Giao diện Tab Mã hóa cổ điển PlayFair.
    """

    def __init__(self, parent):
        super().__init__(parent)
        self.build_ui()

    def build_ui(self):
        title = ttk.Label(
            self,
            text="CÂU 1: MÃ HÓA CỔ ĐIỂN PLAYFAIR",
            font=("Arial", 12, "bold"),
        )
        title.pack(pady=10)

        info = ttk.Label(
            self,
            text="[Khu vực thiết kế giao diện của Thành viên 1: Nhập Key, Hiển thị ma trận 5x5, Mã hóa & Giải mã]",
        )
        info.pack(pady=20)
        # TODO: Thành viên 1 thêm các Entry, Button và Bảng 5x5 tại đây

