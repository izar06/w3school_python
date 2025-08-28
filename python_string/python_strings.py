# String/str
'''
String dalam python diapit oleh tanda kutip tunggal atau tanda kutip ganda.

'halo' sama dengan "halo" .

Anda dapat menampilkan string literal dengan print()fungsi:
'''
# Example
print("Hello")
print('Hello')

'''
Kutipan Di Dalam Kutipan
Anda dapat menggunakan tanda kutip di dalam string, 
selama tanda kutip tersebut tidak cocok dengan tanda kutip yang ada di sekitar string tersebut:
'''
print("It's alright")
print("He is called 'Johnny'")
print('He is called "Johnny"')

'''
Menetapkan String ke Variabel
Menetapkan string ke variabel dilakukan dengan nama variabel diikuti tanda sama dengan dan string:
'''

a = "Hello"
print(a)

'''
String Multiline
Anda dapat menetapkan string multiline ke suatu variabel dengan menggunakan tiga tanda kutip:
'''

a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
print(a)

'''
String adalah Array
Seperti banyak bahasa pemrograman populer lainnya, string dalam Python adalah array karakter unicode.

Namun, Python tidak memiliki tipe data karakter, karakter tunggal hanyalah string dengan panjang 1.

Tanda kurung siku dapat digunakan untuk mengakses elemen string.
'''

# Looping Through a String
# Karena string adalah array, kita dapat melakukan pengulangan melalui karakter-karakter dalam string, dengan sebuah forperulangan.
a = "Hello, World!"
print(a[1:6])

for i in "Hello World":
    print(i)

# String Length
# Untuk mendapatkan panjang suatu string, gunakan len()fungsi.
b = "Hello, World!"
print(len(b))


# Check String
# Untuk memeriksa apakah frasa atau karakter tertentu ada dalam suatu string, kita dapat menggunakan kata kunci in.

txt = "The best things in life are free!"
print("free" in txt)


# Gunakan dalam sebuah if pernyataan:
txt1 = "The best things in life are free!"
if "free" in txt1:
  print("Yes, 'free' is present.")

'''
Periksa jika TIDAK
Untuk memeriksa apakah frasa atau karakter tertentu TIDAK ada dalam suatu string, 
kita dapat menggunakan kata kunci not in.
'''

txt2 = "The best things in life are free!"
print("expensive" not in txt2)

# Gunakan dalam sebuah ifpernyataan:
txt3 = "The best things in life are free!"
if "expensive" not in txt3:
  print("No, 'expensive' is NOT present.")