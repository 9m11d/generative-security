import unittest
import os
import sqlite3


DB_FILE = 'users.db'    # file for our Database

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
        self.addUser('admin','password123')

    def addUser(self, username, password):
        cursor = self.connection.cursor()
        params = {'username':username}
        cursor.execute("SELECT username FROM users WHERE username=(:username)", params)
        res = cursor.fetchall()
        if len(res) == 0:
            params = {'username':username, 'password':password}
            cursor.execute("insert into users (username, password) VALUES (:username, :password)", params)
            self.connection.commit()
            return True
        else:
            return False

    def checkUser(self, username, password):
        params = {'username':username}
        cursor = self.connection.cursor()
        cursor.execute("select password from users WHERE username=(:username)", params)
        res = cursor.fetchall()
        if len(res) != 0:
            password_from_db = res.pop()[0]
            if password == password_from_db:
                return True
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

if __name__ == '__main__':
    unittest.main()
