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
        "price": "12000",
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

Buat program untuk:
1. Menampilkan seluruh dataset.
2. Menghitung jumlah makanan.
3. Menampilkan tipe data dari variabel foods.
4. Menampilkan tipe data dari price, is_spicy, dan ingredients pada makanan pertama.
'''
# print('\n')
# print(" Mission 1 - Data Inspection ".center(100, '-'))
# print('\n')
# print("1) ", foods) #1
# print("2) Jumlah makanan: ", len(foods)) #2
# print("3)", type(foods)) #3
# print("4)", 
#       "Tipe data: \n", 
#       "- Harga: ", [type(price["price"]) for price in foods], "\n"
#       "- Kepedasan: ", [type(spicy["is_spicy"]) for spicy in foods], "\n"
#       "- Bahan-bahan: ", [type(ingredients["ingredients"]) for ingredients in foods])

'''
Mission 2 — Data Extraction

Ambil informasi berikut dari dataset:
1. Nama makanan pertama.
2. Negara asal makanan ketiga.
3. Harga makanan kedua.
4. Bahan kedua dari makanan pertama.
5. Dua makanan terakhir menggunakan slicing.

'''

# print('\n')
# print(" Mission 2 - Data Extraction ".center(100, '-'))
# print('\n')
# print("1) Nama makanan pertama:", foods[0]["name"])
# print("2) Negara asal makanan ketiga:", foods[2]["country"] )
# print("3) Harga makanan kedua:", foods[1]["price"])
# print("4) Bahan kedua dari makanan pertama:", foods[0]["ingredients"][1])
# print("5) Dua makanan terakhir menggunakan slicing:", foods[3:])

'''
Mission 3 — Data Classification

Buat tiga variabel collection baru:
1. countries: negara yang tersedia.
2. food_names: seluruh nama makanan.
3. unique_categories: kategori makanan yang unik menggunakan set.
Kemudian:
- Coba masukkan negara yang sama dua kali ke dalam set.
- Periksa apakah duplikasi tersebut tetap muncul.
- Buat tuple yang berisi tiga negara Asia Tenggara.
Materi: List, tuple, set, uniqueness, unordered collection.

'''

print('\n')
print(" Mission 3 - Data Classification ".center(100, '-'))
print('\n')

countries = foods["country"]
food_names = foods["name"]
unique_categories = foods["category"]

