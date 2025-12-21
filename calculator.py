import math


again = "y"

# تا وقتی کاربر بگه ادامه بده برنامه اجرا میشه
while again == "y":

    print("\nSimple Calculator")
    print("1 -> +")
    print("2 -> -")
    print("3 -> *")
    print("4 -> /")
    print("5 -> abs")
    print("6 -> power")
    print("7 -> sqrt")
    print("8 -> round")
    print("9 -> ceil")
    print("10 -> floor")

    # انتخاب عملیات
    choice = input("Choose an option: ")

    try:
        if choice == "1":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result =", a + b)

        elif choice == "2":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result =", a - b)

        elif choice == "3":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result =", a * b)

        elif choice == "4":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            # چک می‌کنیم تقسیم بر صفر نشه
            if b == 0:
                print("Cannot divide by zero")
            else:
                print("Result =", a / b)

        elif choice == "5":
            a = float(input("Enter a number: "))
            print("Result =", abs(a))

        elif choice == "6":
            a = float(input("Enter number: "))
            b = float(input("Enter power: "))
            print("Result =", pow(a, b))

        elif choice == "7":
            a = float(input("Enter a number: "))
            print("Result =", math.sqrt(a))

        elif choice == "8":
            a = float(input("Enter a number: "))
            # گرد کردن معمولی
            print("Result =", round(a))

        elif choice == "9":
            a = float(input("Enter a number: "))
            # گرد کردن به بالا
            print("Result =", math.ceil(a))

        elif choice == "10":
            a = float(input("Enter a number: "))
            # گرد کردن به پایین
            print("Result =", math.floor(a))

        else:
            print("Wrong choice")

    except:
        # اگه ورودی اشتباه باشه یا خطایی پیش بیاد
        print("Input error happened")

    # پرسیدن اینکه دوباره حساب کنه یا نه
    again = input("Do you want to continue? (y/n): ")

# وقتی کاربر گفت ادامه نده
print("Calculator closed")
