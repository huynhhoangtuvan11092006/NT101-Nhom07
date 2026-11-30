import time
import tkinter as tk
from tkinter import messagebox, scrolledtext, ttk
from algorithms.des_aes_algo import DesAesCipher
from utils.file_helper import copy_to_clipboard, read_text_file, save_text_file


class DesAesTab(ttk.Frame):
    """
    [Câu 3 - Thành viên 3]
    Giao diện Tab Mã hóa đối xứng DES & AES.
    """

    def __init__(self, parent):
        super().__init__(parent)
        self.algo_var = tk.StringVar(value="AES")
        self.aes_bits_var = tk.StringVar(value="128")
        self.mode_var = tk.StringVar(value="CBC")
        self.key_format_var = tk.StringVar(value="Text (UTF-8)")
        self.cipher_format_var = tk.StringVar(value="Base64")
        self.key_var = tk.StringVar()
        self.iv_var = tk.StringVar()
        self.status_var = tk.StringVar(
            value="Sẵn sàng | Chuẩn đệm: PKCS7 Padding | Chọn giải thuật và nhập khóa để bắt đầu."
        )

        self.build_ui()
        self._bind_state_updates()
        self._refresh_controls()

    def build_ui(self):
        self.columnconfigure(0, weight=1)
        self.rowconfigure(2, weight=1)

        # Tiêu đề tab
        title = ttk.Label(
            self,
            text="CÂU 3: MÃ HÓA ĐỐI XỨNG DES & AES (ECB / CBC - PKCS7)",
            font=("Arial", 12, "bold"),
        )
        title.grid(row=0, column=0, pady=(8, 6), padx=10, sticky="w")

        # Khung cấu hình thuật toán, khóa và IV
        config_frame = ttk.LabelFrame(self, text="Cấu hình thuật toán & Khóa", padding=(10, 6))
        config_frame.grid(row=1, column=0, padx=10, pady=(0, 6), sticky="ew")
        config_frame.columnconfigure(1, weight=1)

        # Hàng 1: Giải thuật, Độ dài khóa AES, Mode, Định dạng bản mã
        row1 = ttk.Frame(config_frame)
        row1.grid(row=0, column=0, columnspan=4, sticky="ew", pady=(0, 6))

        ttk.Label(row1, text="Giải thuật:", font=("Arial", 9, "bold")).pack(side="left")
        ttk.Radiobutton(
            row1, text="DES (64-bit)", variable=self.algo_var, value="DES"
        ).pack(side="left", padx=(6, 4))
        ttk.Radiobutton(
            row1, text="AES", variable=self.algo_var, value="AES"
        ).pack(side="left", padx=(2, 8))

        ttk.Label(row1, text="Khóa AES:").pack(side="left")
        self.aes_bits_combo = ttk.Combobox(
            row1,
            textvariable=self.aes_bits_var,
            values=("128", "192", "256"),
            state="readonly",
            width=5,
        )
        self.aes_bits_combo.pack(side="left", padx=(4, 12))

        ttk.Label(row1, text="Chế độ (Mode):", font=("Arial", 9, "bold")).pack(side="left")
        ttk.Radiobutton(row1, text="ECB", variable=self.mode_var, value="ECB").pack(
            side="left", padx=(6, 2)
        )
        ttk.Radiobutton(row1, text="CBC", variable=self.mode_var, value="CBC").pack(
            side="left", padx=(2, 12)
        )

        ttk.Label(row1, text="Bản mã:", font=("Arial", 9, "bold")).pack(side="left")
        ttk.Radiobutton(
            row1, text="Base64", variable=self.cipher_format_var, value="Base64"
        ).pack(side="left", padx=(6, 2))
        ttk.Radiobutton(
            row1, text="Hex", variable=self.cipher_format_var, value="Hex"
        ).pack(side="left", padx=(2, 0))

        # Hàng 2: Nhập Key + Định dạng Key/IV + Nút Sinh khóa
        ttk.Label(config_frame, text="Khóa (Key):", font=("Arial", 9, "bold")).grid(
            row=1, column=0, sticky="w", pady=3
        )
        self.key_entry = ttk.Entry(config_frame, textvariable=self.key_var, font=("Consolas", 10))
        self.key_entry.grid(row=1, column=1, sticky="ew", padx=(6, 6), pady=3)

        self.key_len_label = ttk.Label(config_frame, text="0 / 16 bytes", width=15)
        self.key_len_label.grid(row=1, column=2, sticky="w", padx=(0, 6))

        key_btn_frame = ttk.Frame(config_frame)
        key_btn_frame.grid(row=1, column=3, sticky="e")
        ttk.Combobox(
            key_btn_frame,
            textvariable=self.key_format_var,
            values=("Text (UTF-8)", "Hex"),
            state="readonly",
            width=12,
        ).pack(side="left", padx=(0, 6))
        ttk.Button(key_btn_frame, text="Sinh khóa", command=self._on_generate_key).pack(
            side="left"
        )

        # Hàng 3: Vector khởi tạo (IV) cho CBC
        ttk.Label(config_frame, text="Vector IV (CBC):", font=("Arial", 9, "bold")).grid(
            row=2, column=0, sticky="w", pady=(3, 0)
        )
        self.iv_entry = ttk.Entry(config_frame, textvariable=self.iv_var, font=("Consolas", 10))
        self.iv_entry.grid(row=2, column=1, sticky="ew", padx=(6, 6), pady=(3, 0))

        self.iv_len_label = ttk.Label(config_frame, text="Tự động / 16 bytes", width=18)
        self.iv_len_label.grid(row=2, column=2, sticky="w", padx=(0, 6))

        iv_btn_frame = ttk.Frame(config_frame)
        iv_btn_frame.grid(row=2, column=3, sticky="e")
        self.gen_iv_btn = ttk.Button(iv_btn_frame, text="Sinh IV", command=self._on_generate_iv)
        self.gen_iv_btn.pack(side="left", padx=(0, 4))
        self.clear_iv_btn = ttk.Button(
            iv_btn_frame, text="Xóa IV", command=lambda: self.iv_var.set("")
        )
        self.clear_iv_btn.pack(side="left")

        # Khung dữ liệu Input / Output
        io_frame = ttk.Frame(self)
        io_frame.grid(row=2, column=0, padx=10, pady=2, sticky="nsew")
        io_frame.columnconfigure(0, weight=1)
        io_frame.rowconfigure(0, weight=1)
        io_frame.rowconfigure(2, weight=1)

        # Input Box
        in_group = ttk.LabelFrame(
            io_frame, text="Dữ liệu đầu vào (Bản rõ khi Mã hóa / Bản mã khi Giải mã)", padding=6
        )
        in_group.grid(row=0, column=0, sticky="nsew")
        in_group.columnconfigure(0, weight=1)
        in_group.rowconfigure(0, weight=1)

        self.input_text = scrolledtext.ScrolledText(
            in_group, height=6, wrap="word", font=("Consolas", 10)
        )
        self.input_text.grid(row=0, column=0, sticky="nsew")

        in_tools = ttk.Frame(in_group)
        in_tools.grid(row=0, column=1, sticky="ns", padx=(6, 0))
        ttk.Button(in_tools, text="Đọc File", width=12, command=self._on_read_file).pack(
            pady=(0, 4)
        )
        ttk.Button(
            in_tools,
            text="Xóa Input",
            width=12,
            command=lambda: self.input_text.delete("1.0", tk.END),
        ).pack()

        # Thanh nút hành động chính
        action_bar = ttk.Frame(io_frame)
        action_bar.grid(row=1, column=0, pady=6, sticky="ew")

        ttk.Button(action_bar, text="Mã hóa (Encrypt)", command=self._on_encrypt).pack(
            side="left", padx=(0, 6)
        )
        ttk.Button(action_bar, text="Giải mã (Decrypt)", command=self._on_decrypt).pack(
            side="left", padx=(0, 6)
        )
        ttk.Button(
            action_bar, text="Đưa Output lên Input", command=self._on_swap_output_to_input
        ).pack(side="left", padx=(0, 6))
        ttk.Button(action_bar, text="Làm mới", command=self._on_reset).pack(side="right")

        # Output Box
        out_group = ttk.LabelFrame(io_frame, text="Kết quả đầu ra", padding=6)
        out_group.grid(row=2, column=0, sticky="nsew")
        out_group.columnconfigure(0, weight=1)
        out_group.rowconfigure(0, weight=1)

        self.output_text = scrolledtext.ScrolledText(
            out_group, height=6, wrap="word", font=("Consolas", 10)
        )
        self.output_text.grid(row=0, column=0, sticky="nsew")

        out_tools = ttk.Frame(out_group)
        out_tools.grid(row=0, column=1, sticky="ns", padx=(6, 0))
        ttk.Button(out_tools, text="Copy", width=12, command=self._on_copy_output).pack(
            pady=(0, 4)
        )
        ttk.Button(out_tools, text="Lưu File", width=12, command=self._on_save_file).pack()

        # Thanh trạng thái & thông số kỹ thuật
        status_bar = ttk.Label(
            self,
            textvariable=self.status_var,
            relief="sunken",
            anchor="w",
            padding=(8, 4),
            font=("Arial", 9),
        )
        status_bar.grid(row=3, column=0, padx=10, pady=(4, 8), sticky="ew")

    def _bind_state_updates(self):
        for var in (
            self.algo_var,
            self.aes_bits_var,
            self.mode_var,
            self.key_format_var,
            self.key_var,
            self.iv_var,
        ):
            var.trace_add("write", lambda *_: self._refresh_controls())

    def _required_key_bytes(self) -> int:
        if self.algo_var.get() == "DES":
            return 8
        return DesAesCipher.AES_KEY_SIZES[int(self.aes_bits_var.get())]

    def _required_iv_bytes(self) -> int:
        return 8 if self.algo_var.get() == "DES" else 16

    def _active_key_format(self) -> str:
        return "hex" if self.key_format_var.get() == "Hex" else "utf-8"

    @staticmethod
    def _measure_byte_length(raw_text: str, fmt: str) -> int | None:
        if fmt == "hex":
            cleaned = "".join(raw_text.split())
            try:
                return len(bytes.fromhex(cleaned))
            except ValueError:
                return None
        return len(raw_text.encode("utf-8"))

    def _refresh_controls(self):
        is_aes = self.algo_var.get() == "AES"
        is_cbc = self.mode_var.get() == "CBC"
        fmt = self._active_key_format()

        self.aes_bits_combo.configure(state="readonly" if is_aes else "disabled")

        iv_state = "normal" if is_cbc else "disabled"
        self.iv_entry.configure(state=iv_state)
        self.gen_iv_btn.configure(state=iv_state)
        self.clear_iv_btn.configure(state=iv_state)

        req_key = self._required_key_bytes()
        key_len = self._measure_byte_length(self.key_var.get(), fmt)
        if key_len is None:
            self.key_len_label.configure(text="Hex không hợp lệ", foreground="red")
        else:
            color = "green" if key_len == req_key else "#b45309"
            self.key_len_label.configure(text=f"{key_len} / {req_key} bytes", foreground=color)

        req_iv = self._required_iv_bytes()
        if not is_cbc:
            self.iv_len_label.configure(text="Không dùng (ECB)", foreground="gray")
        elif not self.iv_var.get():
            self.iv_len_label.configure(
                text=f"Tự động ({req_iv} bytes)", foreground="#1d4ed8"
            )
        else:
            iv_len = self._measure_byte_length(self.iv_var.get(), fmt)
            if iv_len is None:
                self.iv_len_label.configure(text="Hex không hợp lệ", foreground="red")
            else:
                color = "green" if iv_len == req_iv else "#b45309"
                self.iv_len_label.configure(text=f"{iv_len} / {req_iv} bytes", foreground=color)

    def _on_generate_key(self):
        req_len = self._required_key_bytes()
        generated = DesAesCipher.generate_random_bytes_str(req_len, self._active_key_format())
        self.key_var.set(generated)
        self.status_var.set(
            f"Đã sinh khóa ngẫu nhiên {req_len} bytes ({req_len * 8}-bit) định dạng {self.key_format_var.get()}."
        )

    def _on_generate_iv(self):
        req_len = self._required_iv_bytes()
        generated = DesAesCipher.generate_random_bytes_str(req_len, self._active_key_format())
        self.iv_var.set(generated)
        self.status_var.set(
            f"Đã sinh IV ngẫu nhiên {req_len} bytes định dạng {self.key_format_var.get()}."
        )

    def _get_input_content(self) -> str:
        # Loại bỏ duy nhất ký tự xuống dòng cuối do widget Text tự thêm
        content = self.input_text.get("1.0", "end-1c")
        return content

    def _set_output_content(self, content: str):
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", content)

    def _run_cipher(self, encrypt: bool):
        data = self._get_input_content()
        if not data:
            messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập dữ liệu đầu vào.")
            return

        key = self.key_var.get()
        if not key:
            messagebox.showwarning("Thiếu khóa", "Vui lòng nhập khóa (Key) hoặc nhấn Sinh khóa.")
            return

        algo = self.algo_var.get()
        mode = self.mode_var.get()
        cipher_fmt = self.cipher_format_var.get()
        key_fmt = self._active_key_format()
        iv = self.iv_var.get() if mode == "CBC" else None

        start = time.perf_counter()
        try:
            if algo == "DES":
                if encrypt:
                    result = DesAesCipher.encrypt_des(data, key, mode, cipher_fmt, iv, key_fmt)
                else:
                    result = DesAesCipher.decrypt_des(data, key, mode, cipher_fmt, iv, key_fmt)
                algo_desc = "DES-64"
            else:
                key_bits = int(self.aes_bits_var.get())
                if encrypt:
                    result = DesAesCipher.encrypt_aes(
                        data, key, mode, cipher_fmt, iv, key_fmt, key_bits=key_bits
                    )
                else:
                    result = DesAesCipher.decrypt_aes(
                        data, key, mode, cipher_fmt, iv, key_fmt, key_bits=key_bits
                    )
                algo_desc = f"AES-{key_bits}"
        except (ValueError, TypeError) as exc:
            messagebox.showerror("Lỗi xử lý", str(exc))
            self.status_var.set(f"Lỗi: {exc}")
            return
        except Exception as exc:
            messagebox.showerror("Lỗi không xác định", f"Đã xảy ra lỗi:\n{exc}")
            self.status_var.set(f"Lỗi không xác định: {exc}")
            return

        elapsed_ms = (time.perf_counter() - start) * 1000
        self._set_output_content(result)

        action_label = "Mã hóa" if encrypt else "Giải mã"
        iv_info = (
            " | IV: Thủ công"
            if (mode == "CBC" and iv)
            else (" | IV: Tự động ghép đầu" if mode == "CBC" else "")
        )
        self.status_var.set(
            f"{action_label} thành công | {algo_desc} | Mode: {mode}{iv_info} | "
            f"Padding: PKCS7 | Định dạng: {cipher_fmt} | "
            f"Input: {len(data.encode('utf-8'))} bytes | Output: {len(result)} ký tự | {elapsed_ms:.2f} ms"
        )

    def _on_encrypt(self):
        self._run_cipher(encrypt=True)

    def _on_decrypt(self):
        self._run_cipher(encrypt=False)

    def _on_read_file(self):
        content = read_text_file()
        if content:
            self.input_text.delete("1.0", tk.END)
            self.input_text.insert("1.0", content)
            self.status_var.set(f"Đã nạp {len(content.encode('utf-8'))} bytes từ file vào Input.")

    def _on_save_file(self):
        content = self.output_text.get("1.0", "end-1c")
        if not content:
            messagebox.showwarning("Cảnh báo", "Chưa có kết quả đầu ra để lưu.")
            return
        if save_text_file(content):
            self.status_var.set("Đã lưu kết quả đầu ra ra file thành công.")

    def _on_copy_output(self):
        content = self.output_text.get("1.0", "end-1c")
        if copy_to_clipboard(self, content):
            self.status_var.set("Đã sao chép kết quả đầu ra vào clipboard.")

    def _on_swap_output_to_input(self):
        content = self.output_text.get("1.0", "end-1c")
        if not content:
            messagebox.showwarning("Cảnh báo", "Chưa có kết quả đầu ra để chuyển.")
            return
        self.input_text.delete("1.0", tk.END)
        self.input_text.insert("1.0", content)
        self.output_text.delete("1.0", tk.END)
        self.status_var.set("Đã chuyển kết quả đầu ra lên ô Input để tiếp tục kiểm thử.")

    def _on_reset(self):
        self.key_var.set("")
        self.iv_var.set("")
        self.input_text.delete("1.0", tk.END)
        self.output_text.delete("1.0", tk.END)
        self.status_var.set("Đã làm mới toàn bộ dữ liệu trên Tab DES & AES.")
