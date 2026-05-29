kategori_barang = ("Makanan", "Minuman", "Alat Tulis") 
print("Kategori barang:") 
for kategori in kategori_barang:
    print(kategori) 
print("-" * 30)

daftar_nama_barang = []  
data_harga_barang = {} 
jumlah_barang = int(input("Masukkan jumlah barang: "))  

for i in range(jumlah_barang):
    nama = input(f"Masukkan nama barang ke-{i+1}: ") 
    harga = int(input(f"Masukkan harga {nama}: "))  
        
    daftar_nama_barang.append(nama)   
    data_harga_barang[nama] = harga   

print("-" * 30)

print("Daftar barang:")  
for barang in daftar_nama_barang:
    
    harga_barang = data_harga_barang[barang]  
    print(f"{barang} - Rp{harga_barang}")  
print("-" * 30)

cari_barang = input("Masukkan nama barang yang dicari: ")  
if cari_barang in data_harga_barang:  
    print(f"Harga {cari_barang} adalah Rp{data_harga_barang[cari_barang]}")  
else:
    print(f"Barang '{cari_barang}' tidak ditemukan.")  