import sqlite3


class Database:
    def __init__(self):
        self.conn = sqlite3.connect("contacts.db")
        self.cursor = self.conn.cursor()

    def check_customer(self, phone):
        self.cursor.execute("SELECT id FROM Contacts WHERE phone = ?", (phone,))
        result = self.cursor.fetchone()

        if result is None:
            return False
        else:
            return True


if __name__ == "__main__":
    db = Database()

    print(db.check_customer("0000000000"))