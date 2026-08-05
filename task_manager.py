import datetime
import os
import hashlib
import re

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def check_password_strength(password):
    if len(password) < 6:
        return False, "Password must be at least 6 characters long."
    if not re.search(r"[A-Z]", password):
        return False, "Password must contain an uppercase letter."
    if not re.search(r"[a-z]", password):
        return False, "Password must contain a lowercase letter."
    if not re.search(r"[0-9]", password):
        return False, "Password must contain a digit."
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False, "Password must contain a special character."
    return True, ""

def user_file(username): return f"{username}_user.txt"
def task_file(username): return f"{username}_tasks.txt"
def status_file(username): return f"{username}_status.txt"

def signup():
    print("\n--- SIGNUP ---")
    username=input("Choose username: ").strip()
    if os.path.exists(user_file(username)):
        print("Username already exists.")
        return
    while True:
        pw=input("Enter password: ")
        cp=input("Confirm password: ")
        if pw!=cp:
            print("Passwords do not match.")
            continue
        ok,msg=check_password_strength(pw)
        if not ok:
            print(msg)
            continue
        break
    name=input("Name: ")
    addr=input("Address: ")
    age=input("Age: ")
    with open(user_file(username),"w") as f:
        f.write(hash_password(pw)+"\n")
        f.write(f"Name: {name}\nAddress: {addr}\nAge: {age}\n")
    print("Signup successful.")
    login()

def login():
    print("\n--- LOGIN ---")
    username=input("Username: ").strip()
    password=input("Password: ")
    if not os.path.exists(user_file(username)):
        print("User not found.")
        return
    with open(user_file(username)) as f:
        stored=f.readline().strip()
    if stored!=hash_password(password):
        print("Incorrect password.")
        return
    print("Login successful.")
    dashboard(username)

def view_data(username):
    with open(user_file(username)) as f:
        f.readline()
        print("\n--- USER DATA ---")
        print(f.read())

def add_tasks(username):
    try:
        n=int(input("Number of tasks: "))
    except:
        print("Invalid input.")
        return
    with open(task_file(username),"a") as f:
        for i in range(1,n+1):
            t=input(f"Task {i}: ")
            target=input("Target: ")
            f.write(f"Task {i}: {t}\nTarget {i}: {target}\n\n")
    print("Tasks added.")

def update_status(username):
    completed=input("Completed tasks: ")
    ongoing=input("Ongoing tasks: ")
    not_started=input("Not started tasks: ")
    with open(status_file(username),"a") as f:
        f.write("\n===== TASK STATUS UPDATE =====\n")
        f.write(f"Timestamp: {datetime.datetime.now()}\n")
        f.write(f"Completed: {completed}\n")
        f.write(f"Ongoing: {ongoing}\n")
        f.write(f"Not Started: {not_started}\n")
    print("Task status updated.")

def view_status(username):
    if not os.path.exists(status_file(username)):
        print("No task status available.")
        return
    with open(status_file(username)) as f:
        print("\n--- TASK STATUS ---")
        print(f.read())

def dashboard(username):
    while True:
        print("\n--- DASHBOARD ---")
        print("1. View User Data")
        print("2. Add Tasks")
        print("3. Update Task Status")
        print("4. View Task Status")
        print("0. Logout")
        ch=input("Enter choice: ").strip()
        if ch=="1":
            view_data(username)
        elif ch=="2":
            add_tasks(username)
        elif ch=="3":
            update_status(username)
        elif ch=="4":
            view_status(username)
        elif ch=="0":
            print("Logged out.")
            break
        else:
            print("Invalid choice.")

if __name__=="__main__":
    print("WELCOME TO TASK MANAGER")
    ch=input("New user? (1=Yes, 0=No): ").strip()
    if ch=="1":
        signup()
    elif ch=="0":
        login()
    else:
        print("Invalid input.")