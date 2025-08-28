# Python memungkinkan Anda menetapkan nilai ke beberapa variabel dalam satu baris:

x, y, z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)


# Dan Anda dapat menetapkan nilai yang sama ke beberapa variabel dalam satu baris:
x = y = z = "Orange"
print(x)
print(y)
print(z)

'''
Jika Anda memiliki sekumpulan nilai dalam suatu list, tupledll., 
Python memungkinkan Anda untuk mengekstrak nilai-nilai tersebut ke dalam variabel. Ini disebut unpacking .
'''

fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x)
print(y)
print(z)

