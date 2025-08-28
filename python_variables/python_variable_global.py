'''
Variabel yang dibuat di luar fungsi (seperti dalam semua contoh di halaman sebelumnya) dikenal sebagai variabel global.

Variabel global dapat digunakan oleh siapa saja, baik di dalam fungsi maupun di luar.
'''

x = "awesome"

def myfunc():
  print("Python is " + x)

myfunc()

'''
Jika Anda membuat variabel dengan nama yang sama di dalam suatu fungsi, 
variabel ini akan bersifat lokal dan hanya dapat digunakan di dalam fungsi tersebut. 
Variabel global dengan nama yang sama akan tetap sama, global, dan dengan nilai aslinya.
'''

# Buat variabel di dalam fungsi, dengan nama yang sama dengan variabel global

x = "awesome"

def myfunc():
  x = "fantastic"
  print("Python is " + x)

myfunc()
print("Python is " + x)

'''
Biasanya, ketika Anda membuat variabel di dalam suatu fungsi, 
variabel tersebut bersifat lokal, dan hanya dapat digunakan di dalam fungsi tersebut.
Untuk membuat variabel global di dalam suatu fungsi, Anda dapat menggunakan globalkata kunci.
'''

# Jika Anda menggunakan globalkata kunci, variabel tersebut termasuk dalam cakupan global:
def myfunc():
  global x
  x = "fantastic"

myfunc()

print("Python is " + x)

# Gunakan juga globalkata kunci jika Anda ingin mengubah variabel global di dalam suatu fungsi.

x = "awesome"
print(x)
def myfunc():
  global x
  x = "fantastic"
  
myfunc()
print(x)
print("Python is " + x)