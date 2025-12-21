# شرط ساده
a = 33    # یه مقدار الکی گذاشتم که تست کنم
b = 200   # اینم بزرگتر گرفتم که شرط کار کنه

if b > a:   # داره چک می‌کنه ببینه b واقعاً از a بزرگتره یا نه
    print("b is greater than a")  # چون بزرگتره، این متن چاپ میشه و خلاص


# اگر و elif و else
a = 33   # دوباره مقداردهی برای مثال بعدی
b = 33   # اینا رو برابر گذاشتم که شرط وسط فعال بشه

if b > a:   # اینجا اجرا نمیشه چون مساوی هستن
    print("b is greater than a")
elif a == b:    # این شرطه میگه اگه برابر بودن بیا داخلش
    print("a and b are equal")  # نتیجه برابری چاپ میشه


# else
a = 200   # مقدار جدید برای تست
b = 33    # اینم کوچیک‌تر گذاشتم

if b > a:  # این غلطه چون b کوچیک‌تره
    print("b is greater than a")
elif a == b:  # اینم اشتباهه چون برابر نیستن
    print("a and b are equal")
else:
    print("a is greater than b")   # فقط این درست درمیاد پس همین چاپ میشه


# نکات and / or / not
a = 200  # اینا نمونه عدد برای شرط‌های ترکیبیه
b = 33
c = 500

if a > b and c > a:   # میگه هر دو شرط باید درست باشن
    print("Both conditions are True")  # چون هر دو واقعا درستن چاپ میشه

if a > b or a > c:    # اینجا فقط یکی کافی باشه درسته
    print("At least one of the conditions is True")  # چون اولی درسته میاد اینجا

if not a > b:   # not میگه برعکس کن، ولی چون a>b درسته، این میشه غلط
    print("a is NOT greater than b")  # پس این چاپ نمیشه


# if تو در تو
x = 41   # عددی که قراره بررسی بشه

if x > 10:   # اول از همه چک میکنه بالای ۱۰ باشه
    print("Above ten,")  # چون ۴۱ هست پس این میاد بیرون
    if x > 20:   # حالا شرط دوم هم چک میشه
        print("and also above 20!")   # اینم درسته پس چاپ میشه
    else:
        print("but not above 20.")  # اگه کمتر از ۲۰ بود این میومد


# شرط با نمره
score = 85   # یه نمره الکی برای تست درجات

if score >= 90:   # شرط برای A
    print("Grade: A")
elif score >= 80 and score < 90:  # اینجا میگه بین ۸۰ تا ۹۰ باشه
    print("Grade: B")  # چون ۸۵ هست این فعال میشه
elif score >= 70:   # اگه بالای ۷۰ باشه ولی B نشه
    print("Grade: C")
else:
    print("Grade: F")  # بقیه حالت‌ها


# match → مثل switch
day = 4   # روز فرضی

match day:  # سوییچ کردن بر اساس مقدار day
    case 1:
        print("Monday")  # اگه ۱ بود اینه
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:    # چون day = ۴ هست، میاد اینجا
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")


# match با default
day = 4   # دوباره مقدار دادم برای تست

match day:
    case 6:
        print("Today is Saturday")  # فقط برای ۶
    case 7:
        print("Today is Sunday")    # فقط برای ۷
    case _:     # یعنی اگر هیچکدوم نبود بیا اینجا
        print("Looking forward to the Weekend")  # این اجرا میشه چون ۴ جزو اون دو تا نبود


# match با شرط اضافه
month = 5   # ماه رو ۵ گذاشتم
day = 4     # روز هم ۴ه

match day:  # چک کردن روز همراه شرط اضافی
    case 1 | 2 | 3 | 4 | 5 if month == 4:  # فقط وقتی ماه ۴ باشه
        print("A weekday in April")
    case 1 | 2 | 3 | 4 | 5 if month == 5:   # چون ماه ۵ه میاد اینجا
        print("A weekday in May")  # پس این چاپ میشه
    case _:
        print("No match")


# حلقه while
i = 1   # شروع از ۱ چون میخوام ۱ تا ۵ رو چاپ کنم

while i < 6:   # تا وقتی کوچیک‌تر از ۶ه بچرخه
    print(i)  # عدد فعلی رو چاپ کن
    i += 1    # هر بار یکی ببر بالا


# break داخل while
i = 1   # ریست عدد

while i < 6:   # حلقه تا ۵ میره
    print(i)  # چاپ مقدار فعلی
    if i == 3:   # وقتی رسید به ۳
        break    # کلا حلقه رو قطع کن
    i += 1       # در غیر این صورت یکی ببر بالا


# continue
i = 0   # مقدار اولیه

while i < 6:   # تا ۵ ادامه داره
    i += 1     # اول یکی زیادش می‌کنیم
    if i == 3:   # اگه ۳ شد
        continue  # از چاپ رد میشه و میره دور بعدی
    print(i)   # بقیه عددها چاپ میشن


# else در while
i = 1   # مقدار اولیه

while i < 6:   # حلقه تا وقتی کمتر از ۶ه
    print(i)  # چاپ عدد
    i += 1    # زیاد کردن مقدار
else:
    print("i is no longer less than 6")   # وقتی دیگه حلقه تموم شد میاد اینجا


# حلقه for
fruits = ["apple", "banana", "cherry"]  # یه لیست ساده میوه

for x in fruits:   # x هر بار یکی از آیتم‌ها میشه
    print(x)       # چاپ هر کدوم


# break در for
fruits = ["apple", "banana", "cherry"]

for x in fruits:  # چرخیدن وسط لیست
    print(x)      # چاپ مقدار فعلی
    if x == "banana":   # اگه banana بود
        break           # همینجا حلقه رو قطع کن


# حالت چک قبل از چاپ
fruits = ["apple", "banana", "cherry"]

for x in fruits:       # حلقه روی لیست
    if x == "banana":  # این بار قبل چاپ چک می‌کنه
        break          # پس banana اصلاً چاپ نمیشه
    print(x)           # بقیه چاپ میشن


print("END")   # آخر برنامه، فقط نشون بده کار تموم شد
