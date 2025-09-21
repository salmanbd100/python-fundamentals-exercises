# Odd or Even: Write a program that checks if a number is odd or even.

num = float(input("Write your number.."))

if num.is_integer():
    if num % 2 == 0:
        print(f"{num} is Even")
    else:
        print(f"{num} is Odd")
else:
    print(f"{num} is not an integer, so it can't be odd or even.")