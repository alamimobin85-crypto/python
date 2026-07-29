def sum(a, b):
    return a + b


def minus(a, b):
    return a - b


def multiply(a, b):
    return a * b


def div(a, b):
    if b == 0:
        return ("صفر در مخرج قابل قبول نیست!!")
    else:
        return a / b


def pow(a, b):
    return a ** b

def sqrt(a , b):
    if b>0 and a>=0:
        return a ** (1 / b)
    else:
        return "در وارد کردن فرجه یا عبارت زیر رادیکالی خود دقت فرمایید"


def mod(a, b):
    if b == 0:
        return ("صفر در مخرج قابل قبول نیست!!")
    else:
        return a % b


def Quotient(a, b):
    if b == 0:
        return ("صفر در مخرج قابل قبول نیست!!")
    else:
        return a // b


number1 = int(input("عدد خود را وارد کنید : "))
operator = input("عملگر خود را وارد کنید : ")
number2 = int(input("عدد دوم خود را وارد کنید : "))

if operator == "+":
    print(sum(number1, number2))
if operator == "-":
    print(minus(number1, number2))
if operator == "*":
    print(multiply(number1, number2))
if operator == "/":
    print(div(number1, number2))
if operator == "^":
    print(pow(number1, number2))
if operator == "%":
    print(mod(number1, number2))
if operator == "⎷":
    print(sqrt(number1, number2))
if operator == "//":
    print(Quotient(number1, number2))
