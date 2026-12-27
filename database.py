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

if __name__ == "__main__":
    db = Database()

    phone = input("Enter phone number: ")

    customer = db.get_customer(phone)

    if customer is None:
        print("Customer not found")
    else:
        print("ID:", customer[0])
        print("First name:", customer[1])
        print("Last name:", customer[2])
        print("Phone:", customer[3])
        print("Age:", customer[4])