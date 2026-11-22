from tkinter import filedialog, messagebox


def read_text_file() -> str:
    """Mở hộp thoại chọn file .txt và trả về nội dung chuỗi."""
    filepath = filedialog.askopenfilename(
        title="Chọn file văn bản",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")],
    )
    if not filepath:
        return ""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        messagebox.showerror("Lỗi đọc file", f"Không thể đọc file:\n{e}")
        return ""


def save_text_file(content: str) -> bool:
    """Mở hộp thoại lưu nội dung chuỗi ra file .txt."""
    filepath = filedialog.asksaveasfilename(
        title="Lưu kết quả ra file",
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")],
    )
    if not filepath:
        return False
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        messagebox.showinfo("Thành công", f"Đã lưu kết quả vào:\n{filepath}")
        return True
    except Exception as e:
        messagebox.showerror("Lỗi lưu file", f"Không thể lưu file:\n{e}")
        return False

