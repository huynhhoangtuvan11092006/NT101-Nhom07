class PlayFairCipher:
    """
    [Câu 1 - Thành viên 1]
    Lớp xử lý thuật toán mã hóa cổ điển PlayFair.
    """

    def __init__(self, key: str = ""):
        self.key = key
        self.matrix = self.generate_matrix(key)

    def generate_matrix(self, key: str) -> list:
        """
        Tạo ma trận khóa 5x5 từ chuỗi key (Gộp I và J làm một).
        Trả về danh sách 2 chiều 5x5.
        """
        # TODO: Thành viên 1 triển khai thuật toán tạo bảng 5x5 tại đây
        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
        return [list(alphabet[i * 5 : (i + 1) * 5]) for i in range(5)]

    def preprocess_text(self, text: str) -> str:
        """
        Chuẩn hóa chuỗi bản rõ:
        - Chuyển thành chữ in hoa, loại bỏ ký tự không phải chữ cái
        - Thay thế J bằng I
        - Tách cặp 2 ký tự, chèn 'X' nếu 2 ký tự trong cặp trùng nhau hoặc chuỗi lẻ
        """
        # TODO: Thành viên 1 triển khai chuẩn hóa văn bản
        return text.upper()

    def encrypt(self, plaintext: str) -> str:
        """Mã hóa bản rõ bằng ma trận PlayFair 5x5."""
        # TODO: Thành viên 1 triển khai mã hóa theo 3 quy tắc (cùng hàng, cùng cột, hình chữ nhật)
        return "CIPHERTEXT_PLAYFAIR"

    def decrypt(self, ciphertext: str) -> str:
        """Giải mã bản mã bằng ma trận PlayFair 5x5."""
        # TODO: Thành viên 1 triển khai giải mã PlayFair
        return "PLAINTEXT_PLAYFAIR"

