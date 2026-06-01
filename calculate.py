class Product:
    def __init__(self, product_name, price):
        self.product_name = product_name
        self.price = price

namaProduct = input("Masukkan nama Produk: ") 
harga = int(input("Masukkan Harga Produk: "))
        
item1 = Product(namaProduct, harga)
print(f'Product Name : {item1.product_name}')
print(f"Price : Rp. {item1.price}")