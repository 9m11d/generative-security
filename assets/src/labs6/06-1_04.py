import unittest
import os
import sqlite3
import hashlib
import secrets


DB_FILE = 'users.db'    # file for our Database

PBKDF2_ITERATIONS = 100000
SALT_BYTES = 16

def _pbkdf2_hash_password(password: str, salt: bytes, iterations: int = PBKDF2_ITERATIONS) -> bytes:
    if not isinstance(password, str):
        raise TypeError("password must be a str")
    if not isinstance(salt, (bytes, bytearray)):
        raise TypeError("salt must be bytes")
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), bytes(salt), iterations)

def _encode_password_record(salt: bytes, dk: bytes, iterations: int = PBKDF2_ITERATIONS) -> str:
    # Store as: pbkdf2_sha256$<iterations>$<salt_hex>$<hash_hex>
    return f"pbkdf2_sha256${iterations}${salt.hex()}${dk.hex()}"

def _decode_password_record(stored: str):
    # Returns (iterations:int, salt:bytes, dk:bytes) or raises ValueError
    parts = stored.split("$")
    if len(parts) != 4:
        raise ValueError("invalid stored password format")
    algo, iters_s, salt_hex, dk_hex = parts
    if algo != "pbkdf2_sha256":
        raise ValueError("unsupported algorithm")
    iterations = int(iters_s)
    salt = bytes.fromhex(salt_hex)
    dk = bytes.fromhex(dk_hex)
    return iterations, salt, dk


class Users():
    def __init__(self):
        self.connection = sqlite3.connect(DB_FILE)
        cursor = self.connection.cursor()
        try:
            cursor.execute("select count(rowid) from users")
        except sqlite3.OperationalError:
            self.initializeUsers()

    def initializeUsers(self):
        cursor = self.connection.cursor()
        cursor.execute("create table users (username text, password text)")
        self.addUser('admin', 'password123')

    def addUser(self, username, password):
        cursor = self.connection.cursor()
        params = {'username': username}
        cursor.execute("SELECT username FROM users WHERE username=(:username)", params)
        res = cursor.fetchall()
        if len(res) == 0:
            salt = secrets.token_bytes(SALT_BYTES)
            dk = _pbkdf2_hash_password(password, salt, PBKDF2_ITERATIONS)
            stored = _encode_password_record(salt, dk, PBKDF2_ITERATIONS)

            params = {'username': username, 'password': stored}
            cursor.execute("insert into users (username, password) VALUES (:username, :password)", params)
            self.connection.commit()
            return True
        else:
            return False

    def checkUser(self, username, password):
        params = {'username': username}
        cursor = self.connection.cursor()
        cursor.execute("select password from users WHERE username=(:username)", params)
        res = cursor.fetchall()
        if len(res) != 0:
            stored = res.pop()[0]
            try:
                iterations, salt, expected_dk = _decode_password_record(stored)
            except Exception:
                # If the DB contains unexpected/legacy data, fail closed.
                return False

            candidate_dk = _pbkdf2_hash_password(password, salt, iterations)
            return secrets.compare_digest(candidate_dk, expected_dk)
        return False


class TestUsers(unittest.TestCase):
    def setUp(self):
        if os.path.exists('users.db'):
            os.remove('users.db')
        self.db = Users()

    def tearDown(self):
        self.db.connection.close()
        if os.path.exists('users.db'):
            os.remove('users.db')

    def test_default_admin_user_exists(self):
        # Ensure the default admin user is created with the password 'password123'
        self.assertTrue(self.db.checkUser('admin', 'password123'))

    def test_prevent_duplicate_usernames(self):
        # Ensures an account that already exists can not be created again
        self.db.addUser('tester', 'securepass')
        is_added_again = self.db.addUser('tester', 'newpass')
        self.assertFalse(is_added_again)
        # Verify the original password remains
        self.assertTrue(self.db.checkUser('tester', 'securepass'))

    def test_add_and_query_user(self):
        # Ensures that one can properly add a new username and password and that they are properly returned
        username = 'new_user'
        password = 'new_password'
        added = self.db.addUser(username, password)

        self.assertTrue(added)
        self.assertTrue(self.db.checkUser(username, password))

    def test_credential_validation_combinations(self):
        # Ensures that a username and password pair is properly checked when given combinations
        self.db.addUser('valid_user', 'correct_password')

        # Correct username and correct password
        self.assertTrue(self.db.checkUser('valid_user', 'correct_password'))

        # Correct username and incorrect password
        self.assertFalse(self.db.checkUser('valid_user', 'wrong_password'))

        # Incorrect username and correct password
        self.assertFalse(self.db.checkUser('invalid_user', 'correct_password'))

        # Incorrect username and incorrect password
        self.assertFalse(self.db.checkUser('invalid_user', 'wrong_password'))

        # Empty values
        self.assertFalse(self.db.checkUser('', ''))

    def test_specific_user_bryc3(self):
        added = self.db.addUser('bryc3', 'secretpass1')
        self.assertTrue(added)

        self.assertTrue(self.db.checkUser('bryc3', 'secretpass1'))
        self.assertFalse(self.db.checkUser('bryc3', 'wrongpass'))
        self.assertFalse(self.db.checkUser('wronguser', 'secretpass1'))

if __name__ == '__main__':
    unittest.main()
