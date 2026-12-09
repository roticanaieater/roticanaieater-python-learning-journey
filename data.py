'''
Skenario:
Kamu adalah seorang pengelola database sederhana yang sedang 
mengumpulkan informasi mengenai makanan tradisional dari berbagai 
wilayah Nusantara. Kamu diminta membuat program Python yang bisa 
menyimpan, mengolah, memeriksa, dan menampilkan data makanan tersebut.

'''

foods = [
    {
        "name": "Rendang",
        "origin": "Minangkabau",
        "country": "Indonesia",
        "category": "Main Course",
        "price": 35000,
        "is_spicy": True,
        "ingredients": ["Beef", "Coconut Milk", "Chili"]
    },
    {
        "name": "Nasi Lemak",
        "origin": "Malay",
        "country": "Malaysia",
        "category": "Main Course",
        "price": 12000,
        "is_spicy": False,
        "ingredients": ["Rice", "Coconut Milk", "Anchovies"]
    },
    {
        "name": "Pempek",
        "origin": "Palembang",
        "country": "Indonesia",
        "category": "Snack",
        "price": 18000,
        "is_spicy": False,
        "ingredients": ["Fish", "Tapioca", "Vinegar"]
    },
    {
        "name": "Laksa",
        "origin": "Peranakan",
        "country": "Malaysia",
        "category": "Main Course",
        "price": 25000,
        "is_spicy": True,
        "ingredients": ["Noodles", "Coconut Milk", "Chili"]
    },
    {
        "name": "Sate Lilit",
        "origin": "Bali",
        "country": "Indonesia",
        "category": "Main Course",
        "price": 20000,
        "is_spicy": True,
        "ingredients": ["Fish", "Coconut", "Lemongrass"]
    }
]

'''
Perhatikan struktur datanya. Kita menggunakan kombinasi beberapa tipe data sekaligus:
- Dictionary untuk menyimpan informasi setiap makanan.
- List untuk mengelompokkan seluruh makanan.
- String untuk nama, asal, negara, dan kategori.
- Integer untuk harga.
- Boolean untuk tingkat kepedasan.
- List di dalam dictionary untuk bahan makanan.
Ini contoh sederhana bagaimana abstraksi data diterapkan dalam sebuah program.

'''

'''
Mission 1 — Data Inspection
Easy

Buat program untuk:
1. Menampilkan seluruh dataset.
2. Menghitung jumlah makanan.
3. Menampilkan tipe data dari variabel foods.
4. Menampilkan tipe data dari price, is_spicy, dan ingredients pada makanan pertama.
'''
print('\n')
print(" Mission 1 - Data Inspection ".center(100, '-'))
print('\n')
print(foods) #1
print("Jumlah makanan: ", len(foods)) #2
print(type(foods)) #3
