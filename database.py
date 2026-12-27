import sqlite3


class Database:
    def __init__(self):
        self.conn = sqlite3.connect("Contacts.db")
        self.cursor = self.conn.cursor()


if __name__ == "__main__":
    db = Database()