import sqlite3

def creattable():
    con = sqlite3.connect("list.db")
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS list(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        LIST TEXT
    )
    """)

    con.commit()
    return con

def add_list(con):
    cur = con.cursor()
    to_do = input("Enter your to-do-list: ")
    cur.execute("INSERT INTO list (LIST) VALUES (?)", (to_do,))
    con.commit()
def view(con):
    cur = con.cursor()
    cur.execute("SELECT * FROM list")
    data = cur.fetchall()

    if data:
        for row in data:
            print(f"{row[0]} : {row[1]}")
    else:
        print("No tasks found.")
def dele(con):
    cur=con.cursor()
    to_do=input("DElete this: ")
    cur.execute("DELETE FROM list WHERE LIST =?",(to_do, ))

    con.commit()
def main():
    con = creattable()

    while True:
        print("\n1. Add To-Do")
        print("2. View To-Do")
        print("3. Delete To-Do")
        print("4. Exit")

        user_input = input("Enter your choice: ")

        match user_input:
            case "1":
                add_list(con)
            case "2":
                view(con)
            case "3":
                dele(con)
            case "4" | "exit" | "leave":
                con.close()
                print("Goodbye!")
                break
            case _:
                print("Invalid choice.")
main()

    
