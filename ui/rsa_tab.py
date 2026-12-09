import json
import tkinter as tk
from tkinter import messagebox, scrolledtext, ttk
from algorithms.rsa_algo import RSACipher


class RSATab(ttk.Frame):
    """
    [Câu 2 - Thành viên 2]
    Giao diện Tab Mã hóa bất đối xứng RSA.
    """

    def __init__(self, parent):
        super().__init__(parent)
        self.rsa = RSACipher()
        self.keys = None
        self.p_var = tk.StringVar()
        self.q_var = tk.StringVar()
        self.e_var = tk.StringVar()
        self.parameter_vars = {
            name: tk.StringVar(value="-")
            for name in ("p", "q", "n", "phi(n)", "e", "d")
        }
        self.build_ui()

    def build_ui(self):
        self.columnconfigure(0, weight=1)
        self.rowconfigure(3, weight=1)

        title = ttk.Label(
            self,
            text="RSA – Mã hóa bất đối xứng",
            font=("Arial", 12, "bold"),
        )
        title.grid(row=0, column=0, padx=10, pady=(8, 6), sticky="w")

        key_frame = ttk.LabelFrame(self, text="Sinh khóa", padding=(8, 5))
        key_frame.grid(row=1, column=0, padx=10, pady=(0, 5), sticky="ew")
        key_frame.columnconfigure(1, weight=1)
        key_frame.columnconfigure(3, weight=1)

        ttk.Label(key_frame, text="p:").grid(row=0, column=0, padx=(0, 4), sticky="w")
        ttk.Entry(key_frame, textvariable=self.p_var, width=12).grid(
            row=0, column=1, padx=(0, 10), sticky="ew"
        )
        ttk.Label(key_frame, text="q:").grid(row=0, column=2, padx=(0, 4), sticky="w")
        ttk.Entry(key_frame, textvariable=self.q_var, width=12).grid(
            row=0, column=3, padx=(0, 10), sticky="ew"
        )
        ttk.Label(key_frame, text="e (tùy chọn):").grid(
            row=0, column=4, padx=(0, 4), sticky="w"
        )
        ttk.Entry(key_frame, textvariable=self.e_var, width=12).grid(
            row=0, column=5, padx=(0, 8), sticky="ew"
        )
        ttk.Button(key_frame, text="Sinh khóa", command=self._on_generate_keys).grid(
            row=0, column=6, sticky="e"
        )

        parameters = ttk.LabelFrame(self, text="Tham số khóa", padding=(8, 4))
        parameters.grid(row=2, column=0, padx=10, pady=(0, 5), sticky="ew")
        for column in range(3):
            parameters.columnconfigure(column, weight=1)
        for index, name in enumerate(("p", "q", "n", "phi(n)", "e", "d")):
            row, column = divmod(index, 3)
            ttk.Label(
                parameters,
                text=f"{name}:",
                font=("Arial", 9, "bold"),
            ).grid(row=row, column=column * 2, padx=(0, 3), pady=1, sticky="w")
            ttk.Label(
                parameters,
                textvariable=self.parameter_vars[name],
                font=("Consolas", 9),
            ).grid(row=row, column=column * 2 + 1, padx=(0, 12), pady=1, sticky="w")

        content = ttk.Frame(self)
        content.grid(row=3, column=0, padx=10, pady=2, sticky="nsew")
        content.columnconfigure(0, weight=1)
        content.columnconfigure(1, weight=1)
        content.rowconfigure(0, weight=1)

        encrypt_frame = ttk.LabelFrame(content, text="Mã hóa", padding=6)
        encrypt_frame.grid(row=0, column=0, padx=(0, 5), sticky="nsew")
        encrypt_frame.columnconfigure(0, weight=1)
        encrypt_frame.rowconfigure(1, weight=1)
        ttk.Label(encrypt_frame, text="Văn bản gốc").grid(row=0, column=0, sticky="w")
        self.plaintext_input = scrolledtext.ScrolledText(
            encrypt_frame, height=5, wrap="word", font=("Consolas", 9)
        )
        self.plaintext_input.grid(row=1, column=0, pady=(2, 4), sticky="nsew")
        ttk.Button(encrypt_frame, text="Mã hóa", command=self._on_encrypt).grid(
            row=2, column=0, pady=(0, 4), sticky="e"
        )
        ttk.Label(encrypt_frame, text="Bản mã (JSON)").grid(row=3, column=0, sticky="w")
        self.ciphertext_output = scrolledtext.ScrolledText(
            encrypt_frame, height=5, wrap="word", font=("Consolas", 9)
        )
        self.ciphertext_output.grid(row=4, column=0, pady=(2, 0), sticky="nsew")
        encrypt_frame.rowconfigure(4, weight=1)

        decrypt_frame = ttk.LabelFrame(content, text="Giải mã", padding=6)
        decrypt_frame.grid(row=0, column=1, padx=(5, 0), sticky="nsew")
        decrypt_frame.columnconfigure(0, weight=1)
        decrypt_frame.rowconfigure(1, weight=1)
        ttk.Label(decrypt_frame, text="Bản mã (JSON array)").grid(
            row=0, column=0, sticky="w"
        )
        self.ciphertext_input = scrolledtext.ScrolledText(
            decrypt_frame, height=5, wrap="word", font=("Consolas", 9)
        )
        self.ciphertext_input.grid(row=1, column=0, pady=(2, 4), sticky="nsew")
        ttk.Button(decrypt_frame, text="Giải mã", command=self._on_decrypt).grid(
            row=2, column=0, pady=(0, 4), sticky="e"
        )
        ttk.Label(decrypt_frame, text="Văn bản sau giải mã").grid(
            row=3, column=0, sticky="w"
        )
        self.plaintext_output = scrolledtext.ScrolledText(
            decrypt_frame, height=5, wrap="word", font=("Consolas", 9)
        )
        self.plaintext_output.grid(row=4, column=0, pady=(2, 0), sticky="nsew")
        decrypt_frame.rowconfigure(4, weight=1)

        ttk.Button(self, text="Xóa dữ liệu", command=self._on_clear).grid(
            row=4, column=0, padx=10, pady=(3, 8), sticky="e"
        )

    def _on_generate_keys(self):
        try:
            p = int(self.p_var.get().strip())
            q = int(self.q_var.get().strip())
            e_text = self.e_var.get().strip()
            e = int(e_text) if e_text else None
            self.keys = self.rsa.generate_keys(p, q, e)
        except (TypeError, ValueError) as exc:
            self.keys = None
            for value in self.parameter_vars.values():
                value.set("-")
            messagebox.showerror("Không thể sinh khóa RSA", str(exc))
            return

        for name in ("p", "q", "n", "e", "d"):
            self.parameter_vars[name].set(str(self.keys[name]))
        self.parameter_vars["phi(n)"].set(str(self.keys["phi_n"]))
        messagebox.showinfo("Sinh khóa thành công", "Đã tạo cặp khóa RSA.")

    def _on_encrypt(self):
        if not self.keys:
            messagebox.showwarning("Chưa có khóa", "Vui lòng sinh khóa RSA trước khi mã hóa.")
            return
        message = self.plaintext_input.get("1.0", "end-1c")
        if not message:
            messagebox.showwarning("Thông điệp không hợp lệ", "Vui lòng nhập văn bản cần mã hóa.")
            return
        try:
            ciphertext = self.rsa.encrypt(message, self.keys)
        except (TypeError, ValueError) as exc:
            messagebox.showerror("Mã hóa thất bại", str(exc))
            return
        self._set_text(self.ciphertext_output, json.dumps(ciphertext, ensure_ascii=True))

    def _on_decrypt(self):
        if not self.keys:
            messagebox.showwarning("Chưa có khóa", "Vui lòng sinh khóa RSA trước khi giải mã.")
            return
        raw_ciphertext = self.ciphertext_input.get("1.0", "end-1c").strip()
        if not raw_ciphertext:
            messagebox.showwarning("Thông điệp không hợp lệ", "Vui lòng nhập bản mã cần giải mã.")
            return
        try:
            ciphertext = json.loads(raw_ciphertext)
            if not isinstance(ciphertext, list):
                raise ValueError("Bản mã phải là JSON array các số nguyên.")
            plaintext = self.rsa.decrypt(ciphertext, self.keys)
        except (json.JSONDecodeError, TypeError, ValueError) as exc:
            messagebox.showerror("Giải mã thất bại", str(exc))
            return
        self._set_text(self.plaintext_output, plaintext)

    @staticmethod
    def _set_text(widget, value: str):
        widget.delete("1.0", tk.END)
        widget.insert("1.0", value)

    def _on_clear(self):
        self.keys = None
        self.p_var.set("")
        self.q_var.set("")
        self.e_var.set("")
        for value in self.parameter_vars.values():
            value.set("-")
        for widget in (
            self.plaintext_input,
            self.ciphertext_output,
            self.ciphertext_input,
            self.plaintext_output,
        ):
            widget.delete("1.0", tk.END)

