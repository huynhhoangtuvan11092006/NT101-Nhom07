import unittest
from unittest.mock import patch

from algorithms.rsa_algo import RSACipher
from ui.rsa_tab import RSATab


class TestRSACipher(unittest.TestCase):
    def setUp(self):
        self.rsa = RSACipher()

    def test_tc01_key_values_and_numeric_example(self):
        keys = self.rsa.generate_keys(61, 53, 17)
        self.assertEqual(keys, {"p": 61, "q": 53, "n": 3233, "phi_n": 3120, "e": 17, "d": 2753})
        ciphertext = self.rsa.encrypt(65, (keys["e"], keys["n"]))
        self.assertEqual(ciphertext, 2790)
        self.assertEqual(self.rsa.decrypt(ciphertext, (keys["d"], keys["n"])), 65)

    def test_tc02_round_trip_message(self):
        keys = self.rsa.generate_keys(61, 53, 17)
        message = "Hello RSA!"
        ciphertext = self.rsa.encrypt(message, (keys["e"], keys["n"]))
        self.assertEqual(self.rsa.decrypt(ciphertext, (keys["d"], keys["n"])), message)

    def test_tc03_rejects_non_prime_p(self):
        with self.assertRaisesRegex(ValueError, "p = 9"):
            self.rsa.generate_keys(9, 53, 17)

    def test_tc04_rejects_non_prime_q(self):
        with self.assertRaisesRegex(ValueError, "q = 15"):
            self.rsa.generate_keys(61, 15, 17)

    def test_tc05_rejects_equal_primes(self):
        with self.assertRaisesRegex(ValueError, "khác nhau"):
            self.rsa.generate_keys(53, 53, 17)

    def test_tc06_rejects_invalid_e(self):
        with self.assertRaisesRegex(ValueError, "gcd"):
            self.rsa.generate_keys(61, 53, 12)

    def test_tc07_round_trip_vietnamese_and_special_characters(self):
        keys = self.rsa.generate_keys(61, 53, 17)
        message = "Tiếng Việt, khoảng trắng! @#$%^&*()\n🙂"
        ciphertext = self.rsa.encrypt(message, (keys["e"], keys["n"]))
        self.assertEqual(self.rsa.decrypt(ciphertext, (keys["d"], keys["n"])), message)

    def test_tc08_rejects_malformed_ciphertext(self):
        keys = self.rsa.generate_keys(61, 53, 17)
        with self.assertRaisesRegex(ValueError, "0 <= C < n"):
            self.rsa.decrypt([keys["n"]], (keys["d"], keys["n"]))

    def test_tc10_round_trip_with_small_modulus(self):
        keys = self.rsa.generate_keys(3, 5, 3)
        self.assertEqual((keys["n"], keys["phi_n"], keys["d"]), (15, 8, 3))
        message = "A\x00é"
        ciphertext = self.rsa.encrypt(message, keys)
        self.assertEqual(self.rsa.decrypt(ciphertext, keys), message)

    def test_tc09_ui_warns_when_key_has_not_been_generated(self):
        tab = object.__new__(RSATab)
        tab.keys = None
        with patch("ui.rsa_tab.messagebox.showwarning") as showwarning:
            tab._on_encrypt()
            tab._on_decrypt()
        self.assertEqual(showwarning.call_count, 2)
        self.assertTrue(all("Chưa có khóa" in call.args[0] for call in showwarning.call_args_list))

    def test_legacy_positional_api_remains_supported(self):
        self.rsa.generate_keys(61, 53, 17)
        ciphertext = self.rsa.encrypt("Compatibility", 17, 3233)
        self.assertEqual(self.rsa.decrypt(ciphertext, 2753, 3233), "Compatibility")


if __name__ == "__main__":
    unittest.main()