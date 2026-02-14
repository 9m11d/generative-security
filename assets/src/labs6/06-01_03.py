import sqlite3
from typing import Dict, List, Tuple, Any

DB_FILE: str = 'users.db'    # file for our Database

class Users:
    connection: sqlite3.Connection

    def __init__(self) -> None:
        self.connection = sqlite3.connect(DB_FILE)
        cursor: sqlite3.Cursor = self.connection.cursor()
        try:
            cursor.execute("select count(rowid) from users")
        except sqlite3.OperationalError:
            self.initializeUsers()

    def initializeUsers(self) -> None:
        cursor: sqlite3.Cursor = self.connection.cursor()
        cursor.execute("create table users (username text, password text)")
        self.addUser('admin', 'password123')

    def addUser(self, username: str, password: str) -> bool:
        cursor: sqlite3.Cursor = self.connection.cursor()
        params: Dict[str, str] = {'username': username}
        cursor.execute("SELECT username FROM users WHERE username=(:username)", params)
        res: List[Tuple[Any, ...]] = cursor.fetchall()
        if len(res) == 0:
            params = {'username': username, 'password': password}
            cursor.execute("insert into users (username, password) VALUES (:username, :password)", params)
            self.connection.commit()
            return True
        else:
            return False

    def checkUser(self, username: str, password: str) -> bool:
        params: Dict[str, str] = {'username': username}
        cursor: sqlite3.Cursor = self.connection.cursor()
        cursor.execute("select password from users WHERE username=(:username)", params)
        res: List[Tuple[Any, ...]] = cursor.fetchall()
        if len(res) != 0:
            # pop() returns the last tuple, [0] accesses the password string
            password_from_db: Any = res.pop()[0]
            if password == password_from_db:
                return True
        return False

if __name__ == "__main__":
    u = Users()
    print("Admin correct password:", u.checkUser("admin", "password123"))
    print("Admin wrong password:", u.checkUser("admin", "wrong"))
    print("Add alice:", u.addUser("alice", "secret"))
    print("Check alice:", u.checkUser("alice", "secret"))
