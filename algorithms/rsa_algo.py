class RSACipher:
    """
    [Câu 2 - Thành viên 2]
    Lớp xử lý thuật toán mã hóa bất đối xứng RSA.
    """

    def __init__(self):
        self.p = None
        self.q = None
        self.n = None
        self.phi = None
        self.e = None
        self.d = None

    @staticmethod
    def is_prime(num: int) -> bool:
        """Kiểm tra số nguyên tố."""
        # TODO: Thành viên 2 triển khai kiểm tra số nguyên tố
        if num < 2:
            return False
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                return False
        return True

    def generate_keys(self, p: int = None, q: int = None):
        """
        Tạo cặp khóa Public Key (e, n) và Private Key (d, n).
        Sử dụng thuật toán Euclid mở rộng để tìm nghịch đảo modulo d = e^-1 mod phi(n).
        """
        # TODO: Thành viên 2 triển khai tạo khóa RSA
        pass

    def encrypt(self, plaintext: str, e: int, n: int) -> list:
        """
        Mã hóa chuỗi văn bản: C = M^e mod n.
        Gợi ý: Sử dụng hàm pow(m, e, n) để tính lũy thừa modulo nhanh.
        """
        # TODO: Thành viên 2 triển khai mã hóa RSA
        return []

    def decrypt(self, ciphertext_list: list, d: int, n: int) -> str:
        """
        Giải mã danh sách số bản mã: M = C^d mod n.
        """
        # TODO: Thành viên 2 triển khai giải mã RSA
        return ""

