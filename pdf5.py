def greet():  # تعریف تابع ساده‌ای به اسم greet
    print("Hello from a function")  # وقتی تابع صدا زده بشه این رشته رو چاپ می‌کنه

greet()  # فراخوانی تابع greet تا پیام چاپ بشه

def my_function():  # تعریف تابع دیگه‌ای به اسم my_function
    print("Hello from a function")  # همون پیام رو داخل تابع چاپ می‌کنه

my_function()  # فراخوانی تابع برای اجرا
my_function()  # دوباره صدا زدن تابع تا نشون بده قابل استفاده مجدده
my_function()  # باز هم فراخوانی تابع

def calculate_sum(a, b):  # تعریف تابعی که دو عدد می‌گیره و جمع می‌کنه
    s = a + b  # جمع دو ورودی رو داخل متغیر s می‌ریزیم
    print("Sum:", s)  # مجموع رو چاپ می‌کنیم

calculate_sum(5, 4)  # فراخوانی تابع با آرگومان‌های 5 و 4

def fahrenheit_to_celsius(fahrenheit):  # تابعی برای تبدیل دما از فارنهایت به سانتی‌گراد
    return (fahrenheit - 32) * 5 / 9  # فرمول تبدیل و برگردوندن نتیجه

print(fahrenheit_to_celsius(77))  # استفاده از تابع و چاپ نتیجه برای 77 درجه فارنهایت
print(fahrenheit_to_celsius(95))  # تست تابع با مقدار 95
print(fahrenheit_to_celsius(50))  # تست تابع با مقدار 50

def get_greeting():  # تعریف تابعی که یه رشته برمی‌گردونه
    return "Hello from a function"  # برگردوندن پیام خوش‌آمدگویی

message = get_greeting()  # گرفتن مقدار برگشتی در متغیر message
print(message)  # چاپ مقدار message

print(get_greeting())  # مستقیم چاپ کردن مقدار برگشتی تابع بدون ذخیره

# توضیح درباره تورفتگی: کد داخل تابع باید داخل تو رفتگی باشه تا تابع رو تعریف کنه 

def greet_with_message():  # تابعی که داخلش چاپ داریم تا تفاوت با بیرون نشون بده
    print('Hello World!')  # این چاپ داخل تابع هست و فقط وقتی تابع صدا زده شد اجرا می‌شه

greet_with_message()  # فراخوانی تابع تا چاپ داخلش انجام بشه
print('Outside function')  # این چاپ بیرون تابعه و همیشه اجرا می‌شه

n = 10  # تعریف متغیر n با مقدار 10 برای مثال استفاده از pass در شرط‌ها
if n > 10:  # شرط نمونه که اگر برقرار باشه باید بعدش چیزی بیاد
    pass  # اینجا pass می‌ذاریم چون فعلاً کاری لازم نیست انجام بشه

print('Hello')  # پیام ساده که بعد از شرط چاپ می‌شه

def future_function():  # تابعی که قرار بعداً پیاده‌سازی بشه
    pass  # گذرا، الان کاری انجام نمیشه ولی ارور هم نمیده

future_function()  # فراخوانی تابع خالی که هیچ کاری نمی‌کنه

def add_numbers(num1, num2):  # تابعی که دو عدد رو جمع میکنه ولی نتیجه رو چاپ می‌کنه
    sum = num1 + num2  # جمع کردن دو عدد و ذخیره در sum
    print("Sum: ", sum)  # چاپ نتیجه جمع

add_numbers(5, 4)  # فراخوانی تابع با آرگومان‌های 5 و 4

def greet_name(name):  # تابعی که اسم می‌گیره و خوش‌آمد می‌گه
    print("Hello", name)  # چاپ سلام همراه اسم ورودی

greet_name("John")  # فرستادن آرگومان "John" به تابع

def my_function2(fname, lname):  # تابعی که اسم و فامیلی می‌گیره
    print(fname + " " + lname)  # اسم و فامیلی رو کنار هم چاپ می‌کنه

my_function2("Emil", "Refsnes")  # فراخوانی تابع با دو آرگومان

def say_hello(name="friend"):  # پارامتر با مقدار پیش‌فرض اگر آرگومان داده نشه ازش استفاده میشه
    print("Hello", name)  # چاپ سلام با اسم یا مقدار پیش‌فرض

say_hello("Emil")  # ارسال اسم Emil
say_hello("Tobias")  # ارسال اسم Tobias
say_hello()  # ارسال هیچ آرگومانی؛ از مقدار پیش‌فرض استفاده میشه
say_hello("Linus")  # ارسال Linus

def print_fruits(fruits):  # تابعی که لیست می‌گیره و هر آیتم رو چاپ می‌کنه
    for fruit in fruits:  # حلقه برای دسترسی به هر میوه در لیست
        print(fruit)  # چاپ اسم میوه

my_fruits = ["apple", "banana", "cherry"]  # ساختن یک لیست میوه‌ها
print_fruits(my_fruits)  # فرستادن لیست به تابع

def print_person(person):  # تابعی که دیکشنری شخص می‌گیره و فیلدها رو چاپ می‌کنه
    print("Name:", person["name"])  # چاپ مقدار کلید name
    print("Age:", person["age"])  # چاپ مقدار کلید age

my_person = {"name": "Emil", "age": 25}  # یک دیکشنری نمونه برای شخص
print_person(my_person)  # ارسال دیکشنری به تابع و چاپ اطلاعاتش

# DOMAIN / SCOPE مثال‌ها
def greet_scope():  # تابع برای نشان دادن متغیرهای محلی
    message = 'Hello'  # تعریف متغیر محلی داخل تابع
    print('Local', message)  # چاپ متغیر محلی

greet_scope()  # فراخوانی تابع تا پیام محلی چاپ بشه
# print(message)  # اگر این خط اجرا بشه خطا میده چون message محلی هست (کامنت شده)

message = 'Hello'  # تعریف متغیر سراسری در سطح ماژول
def greet_global():  # تابعی برای استفاده از متغیر سراسری
    print('Local', message)  # اینجا به متغیر سراسری دسترسی داره و چاپش میکنیم

greet_global()  # فراخوانی تابع که متغیر سراسری رو چاپ می‌کنه
print('Global', message)  # چاپ متغیر سراسری خارج از تابع

def outer():  # تابع بیرونی برای مثال nonlocal
    message = 'local'  # متغیر محلی تابع outer
    def inner():  # تابع درون تابع که می‌خواد مقدار outer رو تغییر بده
        nonlocal message  # اعلام اینکه message متعلق به فضای بیرونی (outer) هست
        message = 'nonlocal'  # تغییر مقدار message در فضای غیر محلی
        print("inner:", message)  # چاپ مقدار جدید داخل inner
    inner()  # فراخوانی تابع درونی
    print("outer:", message)  # چاپ مقدار message بعد از تغییر توسط inner

outer()  # اجرای outer تا رفتار nonlocal دیده بشه

def myfunc():  # تابع برای نشان دادن تابع درون تابع و دسترسی به متغیر خارجی
    x = 300  # متغیر محلی داخل myfunc
    def myinnerfunc():  # تعریف تابع درونی
        print(x)  # دسترسی به x از تابع خارجی و چاپش
    myinnerfunc()  # فراخوانی تابع درونی

myfunc()  # فراخوانی myfunc تا مقدار x چاپ بشه از داخل تابع درونی

# بازگشت (Recursion) مثال‌ها
def countdown(n):  # تابع شمارش معکوس بازگشتی
    if n <= 0:  # حالت پایه که وقتی n صفر یا منفی شد توقف می‌کنیم
        print("Done!")  # چاپ پیام پایان
    else:  # حالت بازگشتی که تابع خودش رو صدا می‌زنه
        print(n)  # چاپ مقدار فعلی n
        countdown(n - 1)  # فراخوانی مجدد تابع با n-1

countdown(5)  # شروع شمارش معکوس از 5

def factorial(n):  # تابع بازگشتی برای محاسبه فاکتوریل
    if n == 0 or n == 1:  # حالت پایه برای فاکتوریل
        return 1  # فاکتوریل 0 و 1 برابر 1 هست
    else:  # حالت بازگشتی که n * فاکتوریل(n-1) برمی‌گردونه
        return n * factorial(n - 1)  # ضرب n در فاکتوریل قبلی

print(factorial(5))  # چاپ فاکتوریل 5 (120)

def fibonacci(n):  # تابع بازگشتی برای دنباله فیبوناچی (نمونه آموزشی)
    if n <= 1:  # دو شرط پایه برای n صفر یا یک
        return n  # برای 0 یا 1 خود n برگردونده میشه
    else:  # حالت بازگشتی جمع دو مقدار قبلی
        return fibonacci(n - 1) + fibonacci(n - 2)  # جمع دو فراخوانی قبلی

print(fibonacci(7))  # چاپ هفتمین عدد فیبوناچی (مثال)

# استفاده از input برای تعامل با کاربر
# نکته: این خط منتظر ورودی کاربر می‌مونه وقتی اجرا بشه
name = input("Enter your name: ")  # گرفتن اسم از کاربر به صورت رشته
print("Hello, " + name)  # خوش‌آمدگویی با اسم وارد شده

