import array
import math

# ساخت یه آرایه عدد صحیح برای تست
arr = array.array('i', [1, 2, 3, 4])

# اضافه کردن عدد جدید به آرایه
arr.append(5)

# تغییر مقدار عنصر دوم آرایه
arr[1] = 10

# نمایش آرایه بعد از تغییرات
print("Array after changes:", arr)

# ساخت یه لیست ساده
lst = [1, 2, 3]

# اضافه کردن عدد به لیست
lst.append(4)

# نمایش لیست
print("List result:", lst)

# ساخت یه آرایه دیگه برای مقایسه با لیست
arr2 = array.array('i', [1, 2, 3])

# اضافه کردن عدد به آرایه
arr2.append(4)

# نمایش آرایه دوم
print("Second array:", arr2)

# گرفتن اسم کاربر برای تست ورودی
name = input("Enter your name so I can say hello: ")

# چاپ پیام خوش‌آمدگویی
print("Hello", name, ", welcome to the program")

# گرفتن چند ورودی مختلف از کاربر
fav_animal = input("Enter your favorite animal (just for fun): ")
fav_color = input("Enter your favorite color: ")
fav_number = input("Enter a number to use in a sentence: ")

# ساخت جمله با ورودی‌ها
print("Result sentence:", fav_color, fav_animal, "with", fav_number, "legs")

# گرفتن عدد برای محاسبه جذر
x = input("Enter a number to calculate its square root: ")

# تبدیل ورودی به عدد و گرفتن جذر
y = math.sqrt(float(x))

# نمایش نتیجه جذر
print("Square root of", x, "is:", y)

# این متغیر برای کنترل درست بودن ورودی عددیه
flag = True

# تا وقتی عدد درست وارد نشه از کاربر می‌پرسه
while flag:

    # گرفتن عدد برای تست معتبر بودن ورودی
    num = input("Enter a number (program checks if it is valid): ")

    try:
        # تلاش برای تبدیل به عدد
        num = float(num)

        # اگه تبدیل شد یعنی ورودی درسته
        print("Valid number entered:", num)
        flag = False

    except:
        # اگه عدد نباشه
        print("This is not a number, try again")

# وقتی ورودی درست شد
print("Input accepted, continuing program")

try:
    # تلاش برای استفاده از متغیر تعریف‌نشده
    print(a)

except NameError:
    # خطای تعریف نشدن متغیر
    print("Error: variable is not defined")

except:
    # سایر خطاها
    print("Some other error happened")

try:
    # یه دستور ساده که خطا نداره
    print("This line has no error")

except:
    print("Error happened")

else:
    # چون خطایی نیست اجرا میشه
    print("Program continued without error")

try:
    # دوباره یه خطای عمدی
    print(b)

except:
    print("Error happened during try block")

finally:
    # همیشه اجرا میشه
    print("Try-except block finished")

# استفاده از توابع ریاضی ساده
print("Minimum value:", min(5, 10, 25))
print("Maximum value:", max(5, 10, 25))

# قدر مطلق عدد
print("Absolute value of -7.25:", abs(-7.25))

# توان
print("4 to the power of 3:", pow(4, 3))

# محاسبه جذر
print("Square root of 64:", math.sqrt(64))

# گرد کردن عدد
print("Round 1.4:", round(1.4))
print("Ceil 1.4:", math.ceil(1.4))
print("Floor 1.4:", math.floor(1.4))
