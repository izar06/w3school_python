# Fungsi Python print()sering digunakan untuk mengeluarkan variabel.
x = "Python is awesome"
print(x)

# Dalam print()fungsi tersebut, Anda mengeluarkan beberapa variabel, dipisahkan dengan koma:
x = "Python"
y = "is"
z = "awesome"
print(x, y, z)

# Anda juga dapat menggunakan +operator untuk mengeluarkan beberapa variabel:
x = "Python "
y = "is "
z = "awesome"
print(x + y + z)


# Untuk angka, +karakter berfungsi sebagai operator matematika:
x = 5
y = 10
print(x + y)

'''
Dalam print()fungsi tersebut
saat Anda mencoba menggabungkan string dan angka dengan + operator, Python akan memberi Anda kesalahan:
'''
x = 5
y = "John"
print(x + y)

'''
Cara terbaik untuk menampilkan beberapa variabel dalam print()fungsi adalah 
dengan memisahkannya dengan koma, yang bahkan mendukung tipe data yang berbeda:
'''

x = 5
y = "John"
print(x, y)

