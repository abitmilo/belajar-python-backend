import json
import os # Library to check if file exists (Pustaka untuk mengecek apakah file ada)

# Name of our file database (Nama file database kita)
DATABASE_FILE = "users.json"

# Function to load data from JSON file (Fungsi untuk membaca data dari file JSON)
def load_database():
    # If the file exists, read it (Jika filenya ada, baca isinya)
    if os.path.exists(DATABASE_FILE):
        with open(DATABASE_FILE, "r") as file:
            return json.load(file)
    # If the file doesn't exist, return an empty list (Jika file belum ada, kembalikan list kosong)
    return []

# Function to save data to JSON file (Fungsi untuk menyimpan data ke file JSON)
def save_database(data):
    with open(DATABASE_FILE, "w") as file:
        # indent=4 makes the JSON file neat and readable 
        # (indent=4 membuat file JSON rapi dan mudah dibaca manusia)
        json.dump(data, file, indent=4)

# Define a function to add a new user (Membuat fungsi untuk menambah user baru)
def add_user(name, age, job):
    # 1. Load existing data from file first (Baca data yang sudah ada di file dulu)
    current_database = load_database()
    
    # 2. Create the new user dictionary (Buat dictionary user baru)
    new_user = {
        "name": name, 
        "age": age, 
        "job": job
    }
    
    # 3. Add new user to the existing list (Tambahkan user baru ke list yang tadi dibaca)
    current_database.append(new_user)
    
    # 4. Save the updated list back to the file (Simpan kembali list yang diperbarui ke file)
    save_database(current_database)
    
    print(f"Success! User '{name}' has been saved to {DATABASE_FILE}.")

def get_birth_year(age):
    current_year = 2026
    return current_year - age

def get_seniority(age): 
    if age >= 24:
        return "Senior"
    else:
        return "Junior"

# ==========================================
# LOOP INPUT DATA (Perulangan Input Data)
# ==========================================
while True:
    print("\n--- Add New User (Tambah User Baru) ---")
    
    input_nama = input("Masukkan Nama : ")
    input_umur = int(input("Add Age : "))
    input_job = input("Add Job : ")
    
    # Run the function (Jalankan fungsi)
    add_user(input_nama, input_umur, input_job)
    
    is_continue = input("\nAdd another user? / Tambah data lagi? (y/n): ")
    if is_continue.lower() == "n":
        print("Stopping data entry... (Menghentikan pengisian data...)")
        break

# ==========================================
# DISPLAY DATA FROM FILE (Menampilkan Data dari File)
# ==========================================
print("\nCurrent Database State (Isi Database Saat Ini):")

# Load the freshest data from file (Baca data paling segar dari file)
final_database = load_database()

for user in final_database:
    year_born = get_birth_year(user["age"])
    seniority_level = get_seniority(user["age"])
    
    # *Fixed quotes bug inside f-string (Memperbaiki kutip ganda di dalam f-string)
    print(f"Name : {user['name']} | Age : {user['age']} | Year Born : {year_born} | Job: {user['job']} | Level : {seniority_level}")