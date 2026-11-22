import base64
# Lưu ý: Cài đặt thư viện bằng lệnh `pip install -r requirements.txt`
# from Crypto.Cipher import DES, AES
# from Crypto.Util.Padding import pad, unpad


class DesAesCipher:
    """
    [Câu 3 - Thành viên 3]
    Lớp xử lý thuật toán mã hóa đối xứng DES và AES.
    """

    @staticmethod
    def encrypt_des(plaintext: str, key: str) -> str:
        """
        Mã hóa DES (Yêu cầu khóa 8 bytes / 64-bit).
        Trả về chuỗi bản mã dạng Base64 hoặc Hex.
        """
        # TODO: Thành viên 3 triển khai mã hóa DES
        return ""

    @staticmethod
    def decrypt_des(ciphertext: str, key: str) -> str:
        """Giải mã DES từ chuỗi Base64 hoặc Hex."""
        # TODO: Thành viên 3 triển khai giải mã DES
        return ""

    @staticmethod
    def encrypt_aes(plaintext: str, key: str) -> str:
        """
        Mã hóa AES (Yêu cầu khóa 16, 24, hoặc 32 bytes tương ứng AES-128/192/256).
        Trả về chuỗi bản mã dạng Base64 hoặc Hex.
        """
        # TODO: Thành viên 3 triển khai mã hóa AES
        return ""

    @staticmethod
    def decrypt_aes(ciphertext: str, key: str) -> str:
        """Giải mã AES từ chuỗi Base64 hoặc Hex."""
        # TODO: Thành viên 3 triển khai giải mã AES
        return ""

