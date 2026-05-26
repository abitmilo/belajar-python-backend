import json
import os

FILE_NAME = "inventory.json"

def load_data():
    if os.path.exists(FILE_NAME):
        with open("FILE_NAME", "r") as file:
            return json.load(file)
    return []

def save_data(data):
    with open("FILE_NAME", "w") as file:
        json.dump(data, file, indent=4)
        
def add_product(name, price, stock):
    database = load_data()
    
    new_item = {
        "name" :name,
        "price":price, 
        "stock":stock
    }
    database.append(new_item)
    
    save_data(database)
    print(f"Success! Product '{name}' has been saved to {FILE_NAME}.")
    
while True:
    print("\n--- Warehouse Inventory (Inventaris Gudang) ---")
    print("1. Add Product (Tambah Produk)")
    print("2. View Products (Lihat Produk)")
    print("3. Exit (Keluar)")
    
    choice = input("Select menu (Pilih Menu) 1/2/3: ")
    
    if choice == "1":
        input_name = input("Product Name (Nama Produk): ")
        input_price = int(input("Price (Harga): "))
        input_stock = int(input("Stock (Stok): "))
        add_product(input_name, input_price, input_stock)
    
    elif choice == "2":
        database = load_data()
        print("\n---- Product List (Daftar Produk) ----")
        for item in database:
            # Gunakan kutip tunggal (' ') untuk memanggil dictionary di dalam f-string
            print(f"Nama: {item['name']} | Harga: {item['price']} | Stok: {item['stock']}")
    elif choice == "3":
        # MENU 3: KELUAR
        print("Exiting program... (Keluar dari program...)")
        break # Tarik rem darurat!
        
    else:
        print("Invalid choice! (Pilihan tidak valid!)")        
        