import tkinter as tk
from tkinter import messagebox, scrolledtext, ttk
from algorithms.playfair_algo import PlayFairCipher


class PlayFairTab(ttk.Frame):
    """
    [Câu 1 - Thành viên 1]
    Giao diện Tab Mã hóa cổ điển PlayFair.
    """

    def __init__(self, parent):
        super().__init__(parent)
        self.key_var = tk.StringVar(value="MONARCHY")
        self.normalized_key_var = tk.StringVar()
        self.digraphs_var = tk.StringVar()
        self.status_var = tk.StringVar(
            value="Sẵn sàng | Nhập khóa và văn bản để mã hóa hoặc giải mã PlayFair."
        )
        self.cipher = PlayFairCipher(self.key_var.get())
        self.matrix_labels: list[list[tk.Label]] = []

        self.build_ui()
        self.update_matrix()

    def build_ui(self):
        self.columnconfigure(0, weight=1)
        self.rowconfigure(2, weight=1)

        # Tiêu đề tab
        title = ttk.Label(
            self,
            text="CÂU 1: MÃ HÓA CỔ ĐIỂN PLAYFAIR (MA TRẬN 5x5)",
            font=("Arial", 12, "bold"),
        )
        title.grid(row=0, column=0, pady=(8, 6), padx=10, sticky="w")

        # Khung nhập khóa (Key)
        key_frame = ttk.LabelFrame(self, text="Cấu hình Khóa (Key)", padding=(10, 8))
        key_frame.grid(row=1, column=0, padx=10, pady=(0, 8), sticky="ew")
        key_frame.columnconfigure(1, weight=1)

        ttk.Label(key_frame, text="Từ khóa:", font=("Arial", 9, "bold")).grid(
            row=0, column=0, padx=(0, 8), sticky="w"
        )
        self.key_entry = ttk.Entry(key_frame, textvariable=self.key_var, font=("Consolas", 10))
        self.key_entry.grid(row=0, column=1, sticky="ew", padx=(0, 8))
        self.key_entry.bind("<KeyRelease>", lambda _e: self.update_matrix())

        ttk.Button(
            key_frame, text="Tạo Ma trận 5x5", command=self.update_matrix
        ).grid(row=0, column=2, padx=(0, 8))

        ttk.Label(
            key_frame,
            textvariable=self.normalized_key_var,
            foreground="#0B4F8A",
            font=("Arial", 9, "italic"),
        ).grid(row=1, column=0, columnspan=3, sticky="w", pady=(6, 0))

        # Khu vực chính: Trái (Ma trận 5x5) - Phải (Input / Output)
        main_pane = ttk.Frame(self)
        main_pane.grid(row=2, column=0, padx=10, pady=(0, 6), sticky="nsew")
        main_pane.columnconfigure(1, weight=1)
        main_pane.rowconfigure(0, weight=1)

        # Cột trái: Ma trận 5x5
        matrix_frame = ttk.LabelFrame(
            main_pane, text="Ma trận khóa 5x5", padding=(12, 10)
        )
        matrix_frame.grid(row=0, column=0, padx=(0, 10), sticky="ns")

        grid_container = tk.Frame(matrix_frame, bg="#CCCCCC", bd=1)
        grid_container.pack(pady=(4, 8))

        for r in range(5):
            row_labels: list[tk.Label] = []
            for c in range(5):
                lbl = tk.Label(
                    grid_container,
                    text="",
                    width=5,
                    height=2,
                    font=("Consolas", 13, "bold"),
                    relief="solid",
                    borderwidth=1,
                    bg="#FFFFFF",
                    fg="#222222",
                )
                lbl.grid(row=r, column=c, padx=1, pady=1)
                row_labels.append(lbl)
            self.matrix_labels.append(row_labels)

        legend_frame = ttk.Frame(matrix_frame)
        legend_frame.pack(fill="x", pady=(4, 0))
        tk.Label(
            legend_frame, text="  ", bg="#D9ECFF", relief="solid", borderwidth=1
        ).pack(side="left", padx=(0, 4))
        ttk.Label(legend_frame, text="Ký tự thuộc khóa").pack(side="left", padx=(0, 10))
        ttk.Label(
            matrix_frame,
            text="* Quy ước: Gộp chữ I và J vào cùng một ô.\n* Ký tự đệm khi tách cặp trùng/lẻ: X (hoặc Q nếu trùng X).",
            foreground="#555555",
            font=("Arial", 8),
            justify="left",
        ).pack(anchor="w", pady=(8, 0))

        # Cột phải: Nhập liệu, Chuẩn hóa & Kết quả
        io_frame = ttk.LabelFrame(
            main_pane, text="Văn bản & Xử lý PlayFair", padding=(10, 8)
        )
        io_frame.grid(row=0, column=1, sticky="nsew")
        io_frame.columnconfigure(0, weight=1)
        io_frame.rowconfigure(1, weight=1)
        io_frame.rowconfigure(5, weight=1)

        ttk.Label(
            io_frame,
            text="Đầu vào (Bản rõ khi Mã hóa / Bản mã khi Giải mã):",
            font=("Arial", 9, "bold"),
        ).grid(row=0, column=0, sticky="w", pady=(0, 4))

        self.input_text = scrolledtext.ScrolledText(
            io_frame, height=5, wrap="word", font=("Consolas", 10)
        )
        self.input_text.grid(row=1, column=0, sticky="nsew", pady=(0, 8))

        ttk.Label(
            io_frame,
            text="Chuỗi sau chuẩn hóa (tách cặp 2 ký tự):",
            font=("Arial", 9, "bold"),
        ).grid(row=2, column=0, sticky="w", pady=(0, 4))

        self.digraphs_entry = ttk.Entry(
            io_frame,
            textvariable=self.digraphs_var,
            state="readonly",
            font=("Consolas", 10),
        )
        self.digraphs_entry.grid(row=3, column=0, sticky="ew", pady=(0, 8))

        # Thanh nút chức năng
        btn_frame = ttk.Frame(io_frame)
        btn_frame.grid(row=4, column=0, sticky="ew", pady=(0, 8))

        ttk.Button(btn_frame, text="Mã hóa (Encrypt)", command=self.handle_encrypt).pack(
            side="left", padx=(0, 6)
        )
        ttk.Button(btn_frame, text="Giải mã (Decrypt)", command=self.handle_decrypt).pack(
            side="left", padx=(0, 6)
        )
        ttk.Button(
            btn_frame, text="Đảo Input ↔ Output", command=self.swap_io
        ).pack(side="left", padx=(0, 6))
        ttk.Button(btn_frame, text="Xóa", command=self.clear_all).pack(side="right")

        ttk.Label(
            io_frame,
            text="Kết quả đầu ra:",
            font=("Arial", 9, "bold"),
        ).grid(row=5, column=0, sticky="w", pady=(0, 4))

        io_frame.rowconfigure(5, weight=0)
        io_frame.rowconfigure(6, weight=1)
        self.output_text = scrolledtext.ScrolledText(
            io_frame, height=5, wrap="word", font=("Consolas", 10), state="disabled"
        )
        self.output_text.grid(row=6, column=0, sticky="nsew")

        # Thanh trạng thái
        status_bar = ttk.Label(
            self,
            textvariable=self.status_var,
            relief="sunken",
            anchor="w",
            padding=(8, 4),
        )
        status_bar.grid(row=3, column=0, padx=10, pady=(0, 8), sticky="ew")

    def update_matrix(self):
        """Cập nhật ma trận 5x5 theo khóa hiện tại."""
        matrix = self.cipher.generate_matrix(self.key_var.get())
        key_chars = set(self.cipher.key)
        display_key = self.cipher.key if self.cipher.key else "(Trống - dùng bảng chữ cái chuẩn)"
        self.normalized_key_var.set(f"Khóa chuẩn hóa: {display_key}")

        for r in range(5):
            for c in range(5):
                ch = matrix[r][c]
                lbl = self.matrix_labels[r][c]
                lbl.config(text="I/J" if ch == "I" else ch)
                if ch in key_chars:
                    lbl.config(bg="#D9ECFF", fg="#0B4F8A")
                else:
                    lbl.config(bg="#FFFFFF", fg="#222222")

    def _set_output(self, text: str):
        self.output_text.config(state="normal")
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", text)
        self.output_text.config(state="disabled")

    def handle_encrypt(self):
        """Xử lý sự kiện nhấn nút Mã hóa."""
        self.update_matrix()
        plaintext = self.input_text.get("1.0", tk.END).strip()
        if not plaintext:
            messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập bản rõ cần mã hóa.")
            return
        try:
            digraphs = self.cipher.get_digraphs(plaintext)
            ciphertext = self.cipher.encrypt(plaintext)
        except ValueError as exc:
            messagebox.showerror("Lỗi dữ liệu", str(exc))
            return

        self.digraphs_var.set(" ".join(digraphs))
        self._set_output(ciphertext)
        self.status_var.set(
            f"Đã mã hóa {len(ciphertext)} ký tự ({len(digraphs)} cặp) bằng PlayFair."
        )

    def handle_decrypt(self):
        """Xử lý sự kiện nhấn nút Giải mã."""
        self.update_matrix()
        ciphertext = self.input_text.get("1.0", tk.END).strip()
        if not ciphertext:
            messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập bản mã cần giải mã.")
            return
        try:
            cleaned = self.cipher.normalize_letters(ciphertext)
            plaintext = self.cipher.decrypt(ciphertext)
        except ValueError as exc:
            messagebox.showerror("Lỗi giải mã", str(exc))
            return

        pairs = [cleaned[i : i + 2] for i in range(0, len(cleaned), 2)]
        self.digraphs_var.set(" ".join(pairs))
        self._set_output(plaintext)
        self.status_var.set(
            f"Đã giải mã {len(plaintext)} ký tự ({len(pairs)} cặp) bằng PlayFair."
        )

    def swap_io(self):
        """Đưa nội dung từ ô Kết quả lên ô Đầu vào để tiện kiểm tra giải mã ngược."""
        output_val = self.output_text.get("1.0", tk.END).strip()
        if not output_val:
            return
        self.input_text.delete("1.0", tk.END)
        self.input_text.insert("1.0", output_val)
        self._set_output("")
        self.digraphs_var.set("")
        self.status_var.set("Đã chuyển kết quả lên ô đầu vào.")

    def clear_all(self):
        """Xóa trắng ô nhập liệu, chuỗi chuẩn hóa và kết quả."""
        self.input_text.delete("1.0", tk.END)
        self.digraphs_var.set("")
        self._set_output("")
        self.status_var.set("Đã xóa dữ liệu nhập và kết quả.")
