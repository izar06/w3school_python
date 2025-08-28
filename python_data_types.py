# Built-in Data Types
'''
Dalam pemrograman, tipe data merupakan konsep penting.

Variabel dapat menyimpan data dengan tipe yang berbeda, dan tipe yang berbeda dapat melakukan hal yang berbeda.

Python memiliki tipe data bawaan berikut, dalam kategori berikut:
Text Type:	str
Numeric Types:	int, float, complex
Sequence Types:	list, tuple, range
Mapping Type:	dict
Set Types:	set, frozenset
Boolean Type:	bool
Binary Types:	bytes, bytearray, memoryview
None Type:	NoneType
'''

# Mendapatkan Tipe Data
# Anda bisa mendapatkan tipe data objek apa pun dengan menggunakan type()fungsi:
x = 5
print(type(x))


'''
Mengatur Tipe Data
Dalam Python, tipe data ditetapkan saat Anda menetapkan nilai ke variabel:
'''

# Example                                       # Type data
a = 'Hello World'                               # str      
b = 20                                          # int
c = 20.5                                        # float
d = 1j                                          # Complex
e = ["apple", "banana", "cherry"]               # list
f = ("apple", "banana", "cherry")               # tuple
g = range(6)                                    # range
h = {"name" : "John", "age" : 36}               # dict/dictionary
i = {"apple", "banana", "cherry"}               # set
j = frozenset({"apple", "banana", "cherry"})    # Frozen set
k = True                                        # bool/boolean
l = b"Hello"                                    # bytes
m = bytearray(5)                                # bytearray
n = memoryview(bytes(5))                        # memoryview
o = None                                        # NoneType


# Mengatur tipe data spesifi
# Jika Anda ingin menentukan tipe data, Anda dapat menggunakan fungsi konstruktor berikut:
a = str('Hello World')                               # str      
b = int(20)                                          # int
c = float(20.5)                                        # float
d = complex(1j)                                          # Complex
e = list(["apple", "banana", "cherry"])               # list
f = tuple(("apple", "banana", "cherry"))               # tuple
g = range(6)                                    # range
h = dict({"name" : "John", "age" : 36})               # dict/dictionary
i = set({"apple", "banana", "cherry"})               # set
j = frozenset({"apple", "banana", "cherry"})    # Frozen set
k = bool(5)                                        # bool/boolean
l = bytes(5)                                    # bytes
m = bytearray(5)                                # bytearray
n = memoryview(bytes(5))                        # memoryview
o = None                                        # NoneType