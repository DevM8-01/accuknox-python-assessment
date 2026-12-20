import csv
import sqlite3
import os

if not os.path.exists("users.csv"):
   with open("users.csv", "w", newline="") as f:
      write = csv.writer(f)
      write.writerow(["name", "email"])
      write.writerows([
["Hafsat Musa", "hafsatm18@gmail.com"],
         ["Ibrahim Tahir", "ibt09@gmail.com"],
        ["Yusuf Paul", "ysp200@hotmail.com"],
         ["Abdulrahman Yakub", "abdulyk390@yahoo.com"],
         ["Adam Jabir", "adamjb12@gmail.com"],
         ["Ahmad Yusuf", "ahmadysf01@aol.com"]

      ])

    
    
    
with sqlite3.connect("users.db") as con:
   cur=con.cursor()
   cur.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, email TEXT NOT NULL UNIQUE)")
   with open("users.csv", "r") as r:
      for row in csv.DictReader(r):
         name = row["name"].strip()
         email = row["email"].strip().lower()
         if not name or "@" not in email: continue
         cur.execute("INSERT OR IGNORE INTO users (name, email) VALUES (?,?)", (name, email))
con.commit()
cur.execute("SELECT id, name, email FROM users")
for user in cur.fetchall():
    print(user)