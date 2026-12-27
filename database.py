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

    def get_customer(self, phone):
        self.cursor.execute("SELECT * FROM Contacts WHERE phone = ? ORDER BY id", (phone,))
        result = self.cursor.fetchone()

        return result

    def add_customer(self, first_name, last_name, phone, age=None):
        if self.check_customer(phone):
            return False

        self.cursor.execute(
            "INSERT INTO Contacts (first_name, last_name, phone, age) VALUES (?, ?, ?, ?)",
            (first_name, last_name, phone, age)
        )
        self.conn.commit()
        return True

    def update_customer(self, phone, first_name, last_name, age):
        customer = self.get_customer(phone)

        if customer is None:
            return False

        self.cursor.execute(
            "UPDATE Contacts SET first_name = ?, last_name = ?, age = ? WHERE id = ?",
            (first_name, last_name, age, customer[0])
        )
        self.conn.commit()
        return True

if __name__ == "__main__":
    db = Database()

    print(db.get_customer("0000000000"))

    print(db.update_customer("0000000000", "John", "Smith", 30))

    print(db.get_customer("0000000000"))