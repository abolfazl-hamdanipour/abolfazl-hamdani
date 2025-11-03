
# ===== بخش 1: چاپ ساده =====
print("Hello, World!")  # چاپ یک متن ساده در خروجی

# ===== بخش 2: متغیرها =====
x = 5   # مقدار عددی برای متغیر x
y = "Hello"  # مقدار رشته‌ای برای y
print(x)  # نمایش مقدار x
print(y)  # نمایش مقدار y

# بررسی نوع داده
print(type(x))  # نمایش نوع x (که فعلا int هست)
print(type(y))  # نمایش نوع y (که str هست)

# ===== بخش 3: تغییر نوع داده =====
# گاهی لازم میشه نوع داده رو عوض کنیم
a = int(3.9)  # اعشار حذف می‌شود
b = float(3)  # تبدیل به اعشاری
c = str(123)  # تبدیل عدد به رشته
print(a, b, c)

# ===== بخش 4: رشته‌ها =====
text = "Python Programming"
print(text[0])  # دسترسی به اولین کاراکتر رشته
print(text[7:18])  # برش قسمتی از رشته

long_str = """
این یه رشته چند خطیه
که می‌تونه کاربردهای خودش رو داشته باشه
"""
print(long_str)
# اف استرینگ برای مرتب سازی بهتر
name = "abolfazl"
age = 20
print(f"{name} is {age} years old")  # f-string برای قالب بندی بهتر
# ===== Escape Characters =====
print("Line1\nLine2")  # رفتن به خط بعد
print("Use \\ to show backslash")  # چاپ بک‌اسلش

# ===== متدهای رشته‌ای 
msg = "   Python Class   "
print(msg.upper())  # حروف بزرگ
print(msg.lower())  # حروف کوچک
print(msg.strip())  # حذف فاصله اضافی
print(msg.replace("Python", "AI"))  # جایگزینی کلمه

# ===== بخش 5: عملگرها 
print(5 + 3)  # جمع
print(5 - 2)  # تفریق
print(6 * 3)  # ضرب
print(7 / 2)  # تقسیم (اعشاری)
print(7 // 2)  # تقسیم صحیح
print(7 % 2)  # باقیمانده
print(2 ** 4)  # توان

# ===== بخش 6: Boolean و شرط 
a = 10
b = 7
print(a > b)  # مقایسه بزرگتر بودن

if a > b:  # شرط ساده
    print("a بزرگتره")
else:
    print("b بزرگتره")

# ===== تابع بررسی نوع 
print(isinstance(a, int))  # بررسی اینکه a عدد صحیح هست یا نه

#  هویت و عضویت 
fruits = ["apple", "banana"]
print("banana" in fruits)  # بررسی وجود عنصر
print("orange" not in fruits)  # بررسی نبودن

#  عملگرهای هویت 
x = [1, 2]
y = [1, 2]
z = x
print(x is z)  # True چون همان آبجکت هستند
print(x == y)  # True چون مقدار یکسان دارند
print(x is y)  # False چون آبجکت‌های متفاوت‌اند

#   لیست ها و unpaking
items = ["A", "B", "C"]
a, b, c = items  # هر مقدار در یک متغیر
print(a, b, c)

#   توابع و محدوده دسترس
txt = "Global Text"  # متغیر سراسری

def show_text():
    print(txt)  # استفاده از متغیر سراسری

show_text()

def change_text():
    global txt  # اعلام تغییر متغیر سراسری
    txt = "متغییر ادیت شد"
change_text()
print(txt)  # مقدار جدید

#  تمرین‌های کوچک 
def welcome(name, age):
    # تابعی که پیام خوش‌آمد می‌دهد
    return f"سلام {name}، سن شما {age} سال است"

print(welcome("ابوالفضل", 20))

def is_even(num):
    # تشخیص زوج یا فرد بودن
    return num % 2 == 0

print(is_even(10))
print(is_even(7))
