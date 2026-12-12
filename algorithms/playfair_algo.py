class PlayFairCipher:
    """
    [Câu 1 - Thành viên 1]
    Lớp xử lý thuật toán mã hóa cổ điển PlayFair (ma trận 5x5, gộp I/J).
    """

    ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

    def __init__(self, key: str = ""):
        self.raw_key = key
        self.key = ""
        self._pos: dict[str, tuple[int, int]] = {}
        self.matrix = self.generate_matrix(key)

    @staticmethod
    def normalize_letters(text: str) -> str:
        """Giữ lại chữ cái ASCII (A-Z), chuyển in hoa và thay J bằng I."""
        return "".join(
            "I" if ch.upper() == "J" else ch.upper()
            for ch in text
            if ch.isascii() and ch.isalpha()
        )

    @classmethod
    def normalize_key(cls, key: str) -> str:
        """Chuẩn hóa khóa và loại bỏ ký tự trùng lặp theo thứ tự xuất hiện."""
        seen: set[str] = set()
        result: list[str] = []
        for ch in cls.normalize_letters(key):
            if ch not in seen:
                seen.add(ch)
                result.append(ch)
        return "".join(result)

    def generate_matrix(self, key: str) -> list[list[str]]:
        """
        Tạo ma trận khóa 5x5 từ chuỗi key (Gộp I và J làm một).
        Trả về danh sách 2 chiều 5x5.
        """
        self.raw_key = key
        self.key = self.normalize_key(key)
        used = set(self.key)
        sequence = list(self.key) + [ch for ch in self.ALPHABET if ch not in used]

        self.matrix = [sequence[i * 5 : (i + 1) * 5] for i in range(5)]
        self._pos = {
            self.matrix[r][c]: (r, c) for r in range(5) for c in range(5)
        }
        return self.matrix

    def get_digraphs(self, text: str) -> list[str]:
        """
        Chuẩn hóa chuỗi bản rõ và tách thành danh sách các cặp 2 ký tự.
        Chèn 'X' (hoặc 'Q' nếu ký tự trùng là 'X') khi cặp trùng hoặc chuỗi lẻ.
        """
        cleaned = self.normalize_letters(text)
        if not cleaned:
            return []

        pairs: list[str] = []
        i = 0
        while i < len(cleaned):
            a = cleaned[i]
            if i + 1 < len(cleaned):
                b = cleaned[i + 1]
                if a == b:
                    pad_char = "Q" if a == "X" else "X"
                    pairs.append(a + pad_char)
                    i += 1
                else:
                    pairs.append(a + b)
                    i += 2
            else:
                pad_char = "Q" if a == "X" else "X"
                pairs.append(a + pad_char)
                i += 1
        return pairs

    def preprocess_text(self, text: str) -> str:
        """
        Chuẩn hóa chuỗi bản rõ:
        - Chuyển thành chữ in hoa, loại bỏ ký tự không phải chữ cái
        - Thay thế J bằng I
        - Tách cặp 2 ký tự, chèn 'X' nếu 2 ký tự trong cặp trùng nhau hoặc chuỗi lẻ
        """
        return "".join(self.get_digraphs(text))

    def _transform_pair(self, a: str, b: str, step: int) -> str:
        """Biến đổi một cặp ký tự theo 3 quy tắc PlayFair (step=1 mã hóa, -1 giải mã)."""
        r1, c1 = self._pos[a]
        r2, c2 = self._pos[b]

        if r1 == r2:
            return self.matrix[r1][(c1 + step) % 5] + self.matrix[r2][(c2 + step) % 5]
        if c1 == c2:
            return self.matrix[(r1 + step) % 5][c1] + self.matrix[(r2 + step) % 5][c2]
        return self.matrix[r1][c2] + self.matrix[r2][c1]

    def encrypt(self, plaintext: str) -> str:
        """Mã hóa bản rõ bằng ma trận PlayFair 5x5."""
        digraphs = self.get_digraphs(plaintext)
        if not digraphs:
            raise ValueError("Bản rõ phải chứa ít nhất một chữ cái (A-Z).")
        return "".join(self._transform_pair(pair[0], pair[1], 1) for pair in digraphs)

    def decrypt(self, ciphertext: str) -> str:
        """Giải mã bản mã bằng ma trận PlayFair 5x5."""
        cleaned = self.normalize_letters(ciphertext)
        if not cleaned:
            raise ValueError("Bản mã phải chứa ít nhất một chữ cái (A-Z).")
        if len(cleaned) % 2 != 0:
            raise ValueError("Bản mã PlayFair hợp lệ phải có số lượng chữ cái chẵn.")

        return "".join(
            self._transform_pair(cleaned[i], cleaned[i + 1], -1)
            for i in range(0, len(cleaned), 2)
        )
