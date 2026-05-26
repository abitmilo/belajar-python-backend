import json
import os

FILE_NAME ="tasks.json"

def load_task():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_task(data):
    with open(FILE_NAME, "w")as file:
        json.dump(data, file, indent=4)
        
def add_task(title, priority):
    database = load_task()
    
    new_task = {
        "title":title,
        "priority": priority,
        "status":"Belum Selesai"
    }
    
    database.append(new_task)
    save_task(database)
    print(f"Success! Task '{title}' has been added. (Berhasil! Tugas ditambahkan.)") 
    
while True:
    print("\n Task Manajer (Manajemen Tugas) : ")
    print("1. Add Task (Tambah Task) : ")
    print("2. View Task (Lihat Tugas) : ")
    print("3. Exit (Keluar)")
    
    choice = input("Select Menu (Pilih Menu) 1/2/3 : ")
    
    if choice == "1":
        input_title = input("Task Title (Judul Tugas)")
        input_priority = input("Priority (Prioritas - High/Medium/Low)")
        add_task(input_title, input_priority)
        
    elif choice == "2":
        database = load_task()
        print("Task List (Daftar Tugas)")
        
        for task in database:
            print(f"Judul: {task['title']} Prioritas : {task['priority']} | Status : {task['status']}")
    
    elif choice == "3":
            print("Exiting Program : Thanks for Accessing program")
            break

    else:
        print("Invalid Choice")