class RSACipher:
    """Tự cài đặt các phép toán RSA và mã hóa văn bản UTF-8 theo khối."""

    def __init__(self):
        self.p = None
        self.q = None
        self.n = None
        self.phi = None
        self.e = None
        self.d = None

    @staticmethod
    def is_prime(num: int) -> bool:
        """Trả về True nếu num là số nguyên tố."""
        if isinstance(num, bool) or not isinstance(num, int) or num < 2:
            return False
        if num % 2 == 0:
            return num == 2
        divisor = 3
        while divisor * divisor <= num:
            if num % divisor == 0:
                return False
            divisor += 2
        return True

    @staticmethod
    def gcd(a: int, b: int) -> int:
        """Tính ước chung lớn nhất không âm."""
        while b:
            a, b = b, a % b
        return abs(a)

    @staticmethod
    def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
        """Trả về (g, x, y), thỏa mãn a*x + b*y = g = gcd(a, b)."""
        old_r, r = abs(a), abs(b)
        old_x, x = 1, 0
        old_y, y = 0, 1
        while r:
            quotient = old_r // r
            old_r, r = r, old_r - quotient * r
            old_x, x = x, old_x - quotient * x
            old_y, y = y, old_y - quotient * y
        return old_r, old_x * (1 if a >= 0 else -1), old_y * (1 if b >= 0 else -1)

    @classmethod
    def mod_inverse(cls, e: int, phi: int) -> int:
        """Tính nghịch đảo modulo của e; báo lỗi nếu nghịch đảo không tồn tại."""
        if any(isinstance(value, bool) or not isinstance(value, int) for value in (e, phi)):
            raise TypeError("e và phi phải là số nguyên.")
        if phi <= 1:
            raise ValueError("phi phải lớn hơn 1.")
        divisor, coefficient, _ = cls.extended_gcd(e, phi)
        if divisor != 1:
            raise ValueError("e không có nghịch đảo modulo phi vì gcd(e, phi) khác 1.")
        return coefficient % phi

    def generate_keys(self, p: int, q: int, e: int | None = None) -> dict:
        """Kiểm tra p, q và trả về đầy đủ các tham số RSA."""
        for name, value in (("p", p), ("q", q)):
            if isinstance(value, bool) or not isinstance(value, int):
                raise TypeError(f"{name} phải là số nguyên.")
            if not self.is_prime(value):
                raise ValueError(f"{name} = {value} không phải là số nguyên tố.")
        if p == q:
            raise ValueError("p và q phải là hai số nguyên tố khác nhau.")

        n = p * q
        phi_n = (p - 1) * (q - 1)
        if e is None:
            e = 65537 if 65537 < phi_n and self.gcd(65537, phi_n) == 1 else 3
            while e < phi_n and self.gcd(e, phi_n) != 1:
                e += 2
        elif isinstance(e, bool) or not isinstance(e, int):
            raise TypeError("e phải là số nguyên.")

        if not 1 < e < phi_n:
            raise ValueError("e phải thỏa mãn 1 < e < phi(n).")
        if self.gcd(e, phi_n) != 1:
            raise ValueError("e không hợp lệ: gcd(e, phi(n)) phải bằng 1.")

        d = self.mod_inverse(e, phi_n)
        self.p, self.q, self.n = p, q, n
        self.phi, self.e, self.d = phi_n, e, d
        return {"p": p, "q": q, "n": n, "phi_n": phi_n, "e": e, "d": d}

    @staticmethod
    def _resolve_key(key, exponent_name: str, n: int | None) -> tuple[int, int]:
        if n is not None:
            exponent = key
        elif isinstance(key, dict):
            exponent = key.get(exponent_name)
            n = key.get("n")
        elif isinstance(key, (tuple, list)) and len(key) == 2:
            exponent, n = key
        else:
            raise ValueError("Khóa phải là cặp (số mũ, n) hoặc dict chứa khóa và n.")

        if any(isinstance(value, bool) or not isinstance(value, int) for value in (exponent, n)):
            raise TypeError("Số mũ khóa và n phải là số nguyên.")
        if exponent < 1 or n <= 1:
            raise ValueError("Số mũ khóa phải dương và n phải lớn hơn 1.")
        return exponent, n

    @staticmethod
    def _byte_digit_width(n: int) -> int:
        width = 1
        capacity = n
        while capacity < 256:
            capacity *= n
            width += 1
        return width

    def encrypt(self, message: str | int, public_key, n: int | None = None):
        """Mã hóa số nguyên hoặc UTF-8 thành danh sách bản mã theo khối."""
        e, n = self._resolve_key(public_key, "e", n)
        if isinstance(message, bool) or not isinstance(message, (str, int)):
            raise TypeError("Thông điệp phải là chuỗi UTF-8 hoặc số nguyên.")
        if isinstance(message, int):
            if not 0 <= message < n:
                raise ValueError("Thông điệp số phải nằm trong khoảng 0 <= M < n.")
            return pow(message, e, n)

        width = self._byte_digit_width(n)
        ciphertext = []
        for byte in message.encode("utf-8"):
            digits = [0] * width
            value = byte
            for index in range(width - 1, -1, -1):
                value, digits[index] = divmod(value, n)
            ciphertext.extend(pow(digit, e, n) for digit in digits)
        return ciphertext

    def decrypt(self, ciphertext, private_key, n: int | None = None):
        """Giải mã số nguyên hoặc danh sách khối về số nguyên/văn bản UTF-8."""
        d, n = self._resolve_key(private_key, "d", n)
        if isinstance(ciphertext, bool):
            raise TypeError("Bản mã không hợp lệ.")
        if isinstance(ciphertext, int):
            if not 0 <= ciphertext < n:
                raise ValueError("Bản mã số phải nằm trong khoảng 0 <= C < n.")
            return pow(ciphertext, d, n)
        if not isinstance(ciphertext, (list, tuple)):
            raise TypeError("Bản mã văn bản phải là danh sách các số nguyên.")

        width = self._byte_digit_width(n)
        if len(ciphertext) % width:
            raise ValueError("Độ dài bản mã không khớp với kích thước khối RSA.")
        if any(
            isinstance(value, bool) or not isinstance(value, int) or not 0 <= value < n
            for value in ciphertext
        ):
            raise ValueError("Bản mã chứa giá trị không hợp lệ (cần 0 <= C < n).")

        plain_bytes = bytearray()
        for offset in range(0, len(ciphertext), width):
            value = 0
            for block in ciphertext[offset : offset + width]:
                value = value * n + pow(block, d, n)
            if value > 255:
                raise ValueError("Bản mã không tạo thành dữ liệu byte hợp lệ.")
            plain_bytes.append(value)
        try:
            return plain_bytes.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise ValueError("Giải mã thất bại: dữ liệu không phải UTF-8 hợp lệ.") from exc

