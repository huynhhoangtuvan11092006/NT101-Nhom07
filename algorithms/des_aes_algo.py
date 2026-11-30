import base64
import binascii
import secrets
import string
from Crypto.Cipher import AES, DES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad


class DesAesCipher:
    """
    [Câu 3 - Thành viên 3]
    Lớp xử lý thuật toán mã hóa đối xứng DES và AES.
    Hỗ trợ chế độ ECB, CBC với chuẩn đệm PKCS7 và định dạng Base64 / Hex.
    """

    AES_KEY_SIZES = {128: 16, 192: 24, 256: 32}
    SUPPORTED_MODES = ("ECB", "CBC")
    SUPPORTED_FORMATS = ("Base64", "Hex")

    @staticmethod
    def _parse_bytes(
        value: str | bytes,
        expected_lengths: tuple[int, ...],
        label: str,
        value_format: str = "utf-8",
    ) -> bytes:
        """Chuyển đổi chuỗi/bytes sang bytes và kiểm tra độ dài hợp lệ."""
        if isinstance(value, bytes):
            raw = value
        elif isinstance(value, str):
            fmt = value_format.strip().lower()
            if fmt == "hex":
                cleaned = "".join(value.split())
                try:
                    raw = bytes.fromhex(cleaned)
                except ValueError as exc:
                    raise ValueError(f"{label} định dạng Hex không hợp lệ.") from exc
            elif fmt in ("utf-8", "utf8", "text"):
                raw = value.encode("utf-8")
            else:
                raise ValueError(f"Định dạng {label} không được hỗ trợ: {value_format}")
        else:
            raise TypeError(f"{label} phải là chuỗi (str) hoặc bytes.")

        if len(raw) not in expected_lengths:
            req_str = "/".join(str(x) for x in expected_lengths)
            raise ValueError(
                f"{label} không hợp lệ: hiện có {len(raw)} bytes, yêu cầu {req_str} bytes."
            )
        return raw

    @staticmethod
    def _encode_output(data: bytes, output_format: str) -> str:
        """Mã hóa bytes bản mã sang chuỗi Base64 hoặc Hex."""
        fmt = output_format.strip().lower()
        if fmt == "base64":
            return base64.b64encode(data).decode("ascii")
        if fmt == "hex":
            return data.hex().upper()
        raise ValueError(
            f"Định dạng đầu ra không hợp lệ: {output_format}. Chỉ hỗ trợ Base64 hoặc Hex."
        )

    @staticmethod
    def _decode_input(ciphertext: str, input_format: str) -> bytes:
        """Giải mã chuỗi bản mã Base64 hoặc Hex về bytes."""
        if not isinstance(ciphertext, str) or not ciphertext.strip():
            raise ValueError("Bản mã đầu vào không được để trống.")

        cleaned = "".join(ciphertext.split())
        fmt = input_format.strip().lower()
        if fmt == "base64":
            try:
                return base64.b64decode(cleaned, validate=True)
            except (binascii.Error, ValueError) as exc:
                raise ValueError("Bản mã Base64 không hợp lệ.") from exc
        if fmt == "hex":
            try:
                return bytes.fromhex(cleaned)
            except ValueError as exc:
                raise ValueError("Bản mã Hex không hợp lệ.") from exc
        raise ValueError(
            f"Định dạng đầu vào không hợp lệ: {input_format}. Chỉ hỗ trợ Base64 hoặc Hex."
        )

    @classmethod
    def _encrypt_block_cipher(
        cls,
        cipher_module,
        plaintext: str,
        key: str | bytes,
        allowed_key_lengths: tuple[int, ...],
        mode: str = "ECB",
        output_format: str = "Base64",
        iv: str | bytes | None = None,
        key_format: str = "utf-8",
    ) -> str:
        """Hàm dùng chung để mã hóa DES/AES theo chế độ ECB hoặc CBC với PKCS7."""
        if not isinstance(plaintext, str):
            raise TypeError("Bản rõ phải là chuỗi (str).")

        key_bytes = cls._parse_bytes(key, allowed_key_lengths, "Khóa (Key)", key_format)
        mode_upper = mode.strip().upper()
        block_size = cipher_module.block_size
        padded_data = pad(plaintext.encode("utf-8"), block_size, style="pkcs7")

        if mode_upper == "ECB":
            cipher = cipher_module.new(key_bytes, cipher_module.MODE_ECB)
            encrypted = cipher.encrypt(padded_data)
        elif mode_upper == "CBC":
            has_explicit_iv = iv is not None and (not isinstance(iv, str) or iv != "")
            if has_explicit_iv:
                iv_bytes = cls._parse_bytes(iv, (block_size,), "Vector khởi tạo (IV)", key_format)
                cipher = cipher_module.new(key_bytes, cipher_module.MODE_CBC, iv=iv_bytes)
                encrypted = cipher.encrypt(padded_data)
            else:
                # Tự sinh IV ngẫu nhiên và ghép vào đầu bản mã để giải mã tự động
                iv_bytes = get_random_bytes(block_size)
                cipher = cipher_module.new(key_bytes, cipher_module.MODE_CBC, iv=iv_bytes)
                encrypted = iv_bytes + cipher.encrypt(padded_data)
        else:
            raise ValueError(f"Chế độ mã hóa không hợp lệ: {mode}. Chỉ hỗ trợ ECB hoặc CBC.")

        return cls._encode_output(encrypted, output_format)

    @classmethod
    def _decrypt_block_cipher(
        cls,
        cipher_module,
        ciphertext: str,
        key: str | bytes,
        allowed_key_lengths: tuple[int, ...],
        mode: str = "ECB",
        input_format: str = "Base64",
        iv: str | bytes | None = None,
        key_format: str = "utf-8",
    ) -> str:
        """Hàm dùng chung để giải mã DES/AES theo chế độ ECB hoặc CBC với PKCS7."""
        key_bytes = cls._parse_bytes(key, allowed_key_lengths, "Khóa (Key)", key_format)
        raw_ct = cls._decode_input(ciphertext, input_format)
        mode_upper = mode.strip().upper()
        block_size = cipher_module.block_size

        if len(raw_ct) == 0 or len(raw_ct) % block_size != 0:
            raise ValueError(
                f"Độ dài bản mã ({len(raw_ct)} bytes) phải là bội số dương của {block_size} bytes."
            )

        if mode_upper == "ECB":
            cipher = cipher_module.new(key_bytes, cipher_module.MODE_ECB)
            padded_plain = cipher.decrypt(raw_ct)
        elif mode_upper == "CBC":
            has_explicit_iv = iv is not None and (not isinstance(iv, str) or iv != "")
            if has_explicit_iv:
                iv_bytes = cls._parse_bytes(iv, (block_size,), "Vector khởi tạo (IV)", key_format)
                payload = raw_ct
            else:
                if len(raw_ct) < block_size * 2:
                    raise ValueError(
                        "Bản mã CBC (kèm IV ở đầu) quá ngắn hoặc thiếu dữ liệu IV."
                    )
                iv_bytes = raw_ct[:block_size]
                payload = raw_ct[block_size:]
            cipher = cipher_module.new(key_bytes, cipher_module.MODE_CBC, iv=iv_bytes)
            padded_plain = cipher.decrypt(payload)
        else:
            raise ValueError(f"Chế độ giải mã không hợp lệ: {mode}. Chỉ hỗ trợ ECB hoặc CBC.")

        try:
            plain_bytes = unpad(padded_plain, block_size, style="pkcs7")
        except ValueError as exc:
            raise ValueError(
                "Giải mã thất bại: padding PKCS7 không hợp lệ (sai khóa, sai IV hoặc sai chế độ)."
            ) from exc

        try:
            return plain_bytes.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise ValueError(
                "Giải mã thất bại: kết quả không phải văn bản UTF-8 hợp lệ (sai khóa hoặc sai IV)."
            ) from exc

    @classmethod
    def encrypt_des(
        cls,
        plaintext: str,
        key: str | bytes,
        mode: str = "ECB",
        output_format: str = "Base64",
        iv: str | bytes | None = None,
        key_format: str = "utf-8",
    ) -> str:
        """
        Mã hóa DES (Yêu cầu khóa 8 bytes / 64-bit).
        Trả về chuỗi bản mã dạng Base64 hoặc Hex.
        """
        return cls._encrypt_block_cipher(
            DES, plaintext, key, (8,), mode, output_format, iv, key_format
        )

    @classmethod
    def decrypt_des(
        cls,
        ciphertext: str,
        key: str | bytes,
        mode: str = "ECB",
        input_format: str = "Base64",
        iv: str | bytes | None = None,
        key_format: str = "utf-8",
    ) -> str:
        """Giải mã DES từ chuỗi Base64 hoặc Hex."""
        return cls._decrypt_block_cipher(
            DES, ciphertext, key, (8,), mode, input_format, iv, key_format
        )

    @classmethod
    def _resolve_aes_key_lengths(cls, key_bits: int | None) -> tuple[int, ...]:
        """Xác định độ dài khóa AES hợp lệ theo số bit (128, 192, 256) hoặc cả 3."""
        if key_bits is None:
            return (16, 24, 32)
        if key_bits not in cls.AES_KEY_SIZES:
            raise ValueError("Độ dài khóa AES chỉ hỗ trợ 128, 192 hoặc 256 bit.")
        return (cls.AES_KEY_SIZES[key_bits],)

    @classmethod
    def encrypt_aes(
        cls,
        plaintext: str,
        key: str | bytes,
        mode: str = "ECB",
        output_format: str = "Base64",
        iv: str | bytes | None = None,
        key_format: str = "utf-8",
        key_bits: int | None = None,
    ) -> str:
        """
        Mã hóa AES (Yêu cầu khóa 16, 24, hoặc 32 bytes tương ứng AES-128/192/256).
        Trả về chuỗi bản mã dạng Base64 hoặc Hex.
        """
        allowed = cls._resolve_aes_key_lengths(key_bits)
        return cls._encrypt_block_cipher(
            AES, plaintext, key, allowed, mode, output_format, iv, key_format
        )

    @classmethod
    def decrypt_aes(
        cls,
        ciphertext: str,
        key: str | bytes,
        mode: str = "ECB",
        input_format: str = "Base64",
        iv: str | bytes | None = None,
        key_format: str = "utf-8",
        key_bits: int | None = None,
    ) -> str:
        """Giải mã AES từ chuỗi Base64 hoặc Hex."""
        allowed = cls._resolve_aes_key_lengths(key_bits)
        return cls._decrypt_block_cipher(
            AES, ciphertext, key, allowed, mode, input_format, iv, key_format
        )

    @staticmethod
    def generate_random_bytes_str(length: int, value_format: str = "utf-8") -> str:
        """Sinh chuỗi khóa hoặc IV ngẫu nhiên đúng độ dài byte theo định dạng Text hoặc Hex."""
        if length <= 0:
            raise ValueError("Độ dài byte phải lớn hơn 0.")
        fmt = value_format.strip().lower()
        if fmt == "hex":
            return get_random_bytes(length).hex().upper()
        if fmt in ("utf-8", "utf8", "text"):
            alphabet = string.ascii_letters + string.digits
            return "".join(secrets.choice(alphabet) for _ in range(length))
        raise ValueError(f"Định dạng không được hỗ trợ: {value_format}")
