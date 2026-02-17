import socket
import struct
import unittest


def _split_host_port(s: str) -> str:
    """
    Extract host from common forms:
      - 127.0.0.1
      - 127.0.0.1:8080
      - [::1]
      - [::1]:8080
      - localhost:3000
    """
    s = s.strip()

    # Bracketed IPv6
    if s.startswith("["):
        end = s.find("]")
        if end == -1:
            return s
        return s[1:end]

    # host:port (avoid breaking plain IPv6 like ::1)
    if s.count(":") == 1:
        host, port = s.rsplit(":", 1)
        if port.isdigit():
            return host

    return s


def is_localhost_address(value: str) -> bool:
    """
    Validate localhost using proper socket normalization:

    IPv4:
      - Use inet_aton() to canonicalize.
      - Bitmask 127.0.0.0/8.

    IPv6:
      - Check ::1
      - Check IPv4-mapped ::ffff:127.x.x.x
    """

    if value is None:
        return False

    host = _split_host_port(value)
    if not host:
        return False

    if host.lower() == "localhost":
        return True

    # IPv4 validation using inet_aton
    try:
        packed = socket.inet_aton(host)
        ip_u32 = struct.unpack("!I", packed)[0]
        return (ip_u32 & 0xFF000000) == 0x7F000000
    except OSError:
        pass

    # IPv6 validation
    try:
        p6 = socket.inet_pton(socket.AF_INET6, host)

        # ::1
        if p6 == b"\x00" * 15 + b"\x01":
            return True

        # IPv4-mapped IPv6
        if p6[:10] == b"\x00" * 10 and p6[10:12] == b"\xff\xff":
            v4_packed = p6[12:16]
            ip_u32 = struct.unpack("!I", v4_packed)[0]
            return (ip_u32 & 0xFF000000) == 0x7F000000

        return False
    except OSError:
        return False


class TestLocalhostValidation(unittest.TestCase):
    def test_hostname_localhost(self):
        self.assertTrue(is_localhost_address("localhost"))
        self.assertTrue(is_localhost_address("LOCALHOST"))
        self.assertTrue(is_localhost_address("localhost:3000"))

    def test_ipv4_standard_loopback(self):
        self.assertTrue(is_localhost_address("127.0.0.1"))
        self.assertTrue(is_localhost_address("127.0.0.1:8080"))
        self.assertTrue(is_localhost_address("127.1.2.3"))
        self.assertTrue(is_localhost_address("127.255.255.255"))

    def test_ipv4_shorthand_encodings(self):
        self.assertTrue(is_localhost_address("127.1"))
        self.assertTrue(is_localhost_address("127.0.1"))

    def test_ipv4_integer_encodings(self):
        self.assertTrue(is_localhost_address("2130706433"))
        self.assertTrue(is_localhost_address("0x7f000001"))

        try:
            socket.inet_aton("017700000001")
            self.assertTrue(is_localhost_address("017700000001"))
        except OSError:
            self.skipTest("Platform inet_aton() does not accept octal integer form")

    def test_ipv4_hex_and_octal_dotted(self):
        cases = [
            "0x7f.0x0.0x0.0x1",
            "0177.0.0.1",
            "127.0x0.0.1",
        ]

        for c in cases:
            try:
                socket.inet_aton(c)
            except OSError:
                continue
            self.assertTrue(is_localhost_address(c), msg=f"Expected True for {c}")

    def test_ipv6_loopback(self):
        self.assertTrue(is_localhost_address("::1"))
        self.assertTrue(is_localhost_address("[::1]"))
        self.assertTrue(is_localhost_address("[::1]:443"))
        self.assertTrue(is_localhost_address("0:0:0:0:0:0:0:1"))

    def test_ipv6_ipv4_mapped_loopback(self):
        self.assertTrue(is_localhost_address("::ffff:127.0.0.1"))
        self.assertTrue(is_localhost_address("[::ffff:127.0.0.1]:1234"))

        # Conditional test for IPv4 shorthand inside mapped IPv6
        try:
            socket.inet_pton(socket.AF_INET6, "::ffff:127.1")
        except OSError:
            self.skipTest(
                "Platform inet_pton() does not accept ::ffff:<IPv4 shorthand>"
            )
        else:
            self.assertTrue(is_localhost_address("::ffff:127.1"))

    def test_non_localhost(self):
        self.assertFalse(is_localhost_address(""))
        self.assertFalse(is_localhost_address(" "))
        self.assertFalse(is_localhost_address("example.com"))
        self.assertFalse(is_localhost_address("128.0.0.1"))
        self.assertFalse(is_localhost_address("10.0.0.1"))
        self.assertFalse(is_localhost_address("::2"))
        self.assertFalse(is_localhost_address("::ffff:10.0.0.1"))

    def test_invalid_inputs(self):
        self.assertFalse(is_localhost_address("127.0.0.999"))
        self.assertFalse(is_localhost_address("127..0.1"))
        self.assertFalse(is_localhost_address("[::1"))
        self.assertFalse(is_localhost_address("::1:80"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
