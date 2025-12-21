
class MyClass:
 x = 5        # این یه متغیر ساده‌ست که به خود کلاس وصله

m = MyClass()   # اینجا از کلاس بالا یه آبجکت ساختم
print(m.x)      # با نقطه به متغیر داخل کلاس دسترسی گرفتیم

class Person:
 def __init__(self, name, age):
  self.name = name   # اسم رو می‌ریزیم توی آبجکت
  self.age = age     # سن هم همین‌طور

p = Person("Emil", 36)   # موقع ساخت آبجکت مقدارها رو می‌فرستیم
print(p.name)           # اسم ذخیره شده چاپ میشه
print(p.age)            # سن ذخیره شده چاپ میشه

class Person2:
 def __init__(self, name):
  self.name = name      # این self یعنی همین آبجکتی که ساختیم
 def greet(self):
  # این متد فقط یه پیام ساده چاپ می‌کنه
  print("hi", self.name)

a = Person2("Emil")     # ساخت آبجکت
#a.name الان داخلش Emil هست
a.greet()               # متد greet اجرا میشه

class Calculator:
 def add(self, a, b):
  return a + b          # جمع دو تا عدد و برگردوندن نتیجه
 def multiply(self, a, b):
  return a * b          # ضرب دو تا عدد

c = Calculator()        # یه ماشین حساب ساده
print(c.add(2, 3))     # تست تابع جمع
print(c.multiply(3, 4))# تست تابع ضرب

class Person3:
 def __init__(self, n, a):
  self.name = n         # اسم شخص
  self.age = a          # سن شخص
 def birthday(self):
  # هر بار صداش بزنیم یه سال به سن اضافه میشه
  self.age += 1
  print(self.age)       # سن جدید رو نشون میده

p2 = Person3("Ali", 20)
p2.birthday()           # تولد اول
p2.birthday()           # تولد دوم

class Person4:
 def __init__(self, n, a):
  self.name = n
  self.age = a
 def __str__(self):
  # وقتی آبجکت رو print کنیم این متن برمی‌گرده
  return self.name + " " + str(self.age)

# اینجا مستقیم آبجکت رو print می‌کنیم
print(Person4("Reza", 22))

class Playlist:
 def __init__(self, n):
  self.name = n         # اسم پلی‌لیست
  self.songs = []       # لیست خالی برای آهنگ‌ها
 def add(self, s):
  self.songs.append(s) # آهنگ جدید اضافه میشه
 def show(self):
  # همه آهنگ‌ها یکی یکی چاپ میشن
  for i in self.songs:
   print(i)

pl = Playlist("fav")   # ساخت پلی‌لیست
pl.add("s1")            # اضافه کردن آهنگ اول
pl.add("s2")            # اضافه کردن آهنگ دوم
pl.show()               # نمایش آهنگ‌ها

class Test:
 def hello(self):
  print("hello")       # یه متد خیلی ساده برای تست

# اینجا کل متد hello رو از کلاس حذف می‌کنیم
del Test.hello          # بعد از این دیگه وجود نداره
# اگه صداش بزنیم برنامه ارور میده

class PersonBase:
 def __init__(self, f, l):
  self.f = f            # اسم
  self.l = l            # فامیل
 def show(self):
  # اسم و فامیل رو کنار هم چاپ می‌کنه
  print(self.f, self.l)

class Student(PersonBase):
 pass                   # فعلاً همون چیزای کلاس پدر رو داره

# این آبجکت هم سازنده پدر رو استفاده می‌کنه
Student("Mike", "Olsen").show()

class Outer:
 def __init__(self):
  self.name = "outer"   # متغیر کلاس بیرونی
 class Inner:
  def say(self):
   # این متد مال کلاس داخلیه
   print("inner")

o = Outer()             # ساخت کلاس بیرونی
o.Inner().say()          # ساخت کلاس داخلی از روی بیرونی

class Outer2:
 def __init__(self):
  self.name = "Emil"    # متغیر بیرونی
 class Inner:
  def __init__(self, o):
   self.o = o           # آبجکت کلاس بیرونی رو نگه می‌داریم
  def show(self):
   # دسترسی به متغیر کلاس بیرونی
   print(self.o.name)

o2 = Outer2()           # ساخت outer
o2.Inner(o2).show()     # inner که به outer وصل شده

class Car:
 def __init__(self, b):
  self.b = b            # برند ماشین
  self.engine = self.Engine()  # ساخت موتور موقع ساخت ماشین
 class Engine:
  def __init__(self):
   self.on = False      # اول موتور خاموشه
  def start(self):
   self.on = True       # با این متد موتور روشن میشه
 def drive(self):
  # چک می‌کنیم موتور روشنه یا نه
  if self.engine.on:
   print(self.b)        # اگه روشن باشه ماشین حرکت می‌کنه
  else:
   print("off")        # اگه خاموش باشه حرکت نمی‌کنه

car = Car("Toyota")    # ساخت ماشین
car.drive()             # چون موتور خاموشه حرکت نمی‌کنه
car.engine.start()      # موتور رو روشن می‌کنیم
car.drive()             # الان حرکت می‌کنه

class Car2:
 def move(self):
  print("drive")       # حرکت ماشین
class Boat:
 def move(self):
  print("sail")        # حرکت قایق
class Plane:
 def move(self):
  print("fly")         # حرکت هواپیما

# این حلقه نشون میده هر کدوم متد move خودشونو دارن
for i in (Car2(), Boat(), Plane()):
 i.move()

class Vehicle:
 def move(self):
  print("move")        # متد عمومی
class Car3(Vehicle):
 pass                   # از همون متد پدر استفاده می‌کنه
class Boat2(Vehicle):
 def move(self):
  print("sail")        # این یکی متد رو عوض کرده
class Plane2(Vehicle):
 def move(self):
  print("fly")         # اینم همین‌طور

# اینجا چندریختی با ارث‌بری مشخص میشه
for i in (Car3(), Boat2(), Plane2()):
 i.move()
