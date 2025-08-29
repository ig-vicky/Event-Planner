import pandas as pd
import mysql.connector as ms

pd.set_option('display.max_columns', None)
pd.set_option('display.max_colwidth', None)

# Connect to database
mycon = ms.connect(
    host="localhost",
    user="root",
    passwd="admin123" \
    "",
    database="event_planner"
)

if mycon.is_connected():
    print("\n" + "*"*80)
    print("\t\tWELCOME TO EVENT PLANNER WITH SQL")
    print("*"*80)
else:
    print("❌ Could not connect to MySQL")

# ---------------- USER HANDLING ---------------- #
def add_user():
    cur = mycon.cursor()
    ID = int(input("Enter login id: "))
    Name = input("Enter user name: ")
    passwd = input("Enter password: ")
    try:
        cur.execute("INSERT INTO login (login_id, name, passwd) VALUES (%s, %s, %s)", (ID, Name, passwd))
        mycon.commit()
        print(f"✅ User '{Name}' added.")
    except ms.Error as e:
        print(f"❌ Error: {e}")

def update_user():
    cur = mycon.cursor()
    ID = int(input("Enter user id to update: "))
    passwd = input("Enter new password: ")
    cur.execute("UPDATE login SET passwd=%s WHERE login_id=%s", (passwd, ID))
    mycon.commit()
    print(f"✅ Password updated for User ID {ID}")

def show_users():
    d = pd.read_sql("SELECT * FROM login", mycon)
    print("\n📌 User List")
    print(d)

# ---------------- FESTIVAL HANDLING (GENERIC) ---------------- #
def add_item(table):
    cur = mycon.cursor()
    ID = int(input("Enter item id: "))
    Name = input("Enter item name: ")
    avg_price = int(input("Enter price: "))
    availability = input("Is the item available? ")
    link = input("Provide a link for the item: ")
    try:
        cur.execute(f"INSERT INTO {table} (id, name, price, availability, link) VALUES (%s, %s, %s, %s, %s)",
                    (ID, Name, avg_price, availability, link))
        mycon.commit()
        print(f"✅ New {table} item '{Name}' added.")
    except ms.Error as e:
        print(f"❌ Error: {e}")

def update_item(table):
    cur = mycon.cursor()
    ID = int(input("Enter item id to update: "))
    price = int(input("Enter new price: "))
    cur.execute(f"UPDATE {table} SET price=%s WHERE id=%s", (price, ID))
    mycon.commit()
    print(f"✅ {table} item with ID {ID} updated.")

def show_items(table):
    d = pd.read_sql(f"SELECT * FROM {table}", mycon)
    print(f"\n📌 {table.capitalize()} Items")
    print(d)

# ---------------- MAIN MENU ---------------- #
def admin_menu():
    print("\n--- ADMIN MENU ---")
    print("1. Add User")
    print("2. Show Users")
    print("3. Add Festival Item")
    print("4. Update Festival Item")
    print("5. Show Festival Items")
    ch = int(input("Enter choice: "))
    if ch == 1:
        add_user()
    elif ch == 2:
        show_users()
    elif ch == 3:
        tbl = input("Enter table name: ")
        add_item(tbl)
    elif ch == 4:
        tbl = input("Enter table name: ")
        update_item(tbl)
    elif ch == 5:
        tbl = input("Enter table name: ")
        show_items(tbl)
    else:
        print("❌ Invalid choice")

def user_menu():
    print("\n--- USER MENU ---")
    print("1. Reset Password")
    print("2. Show Festival Items")
    ch = int(input("Enter choice: "))
    if ch == 1:
        update_user()
    elif ch == 2:
        tbl = input("Enter table name: ")
        show_items(tbl)
    else:
        print("❌ Invalid choice")

if __name__ == "__main__":
    sel = int(input("If Admin enter 1, If User enter 2: "))
    if sel == 1:
        admin_menu()
    elif sel == 2:
        user_menu()
    else:
        print("❌ Invalid selection")
