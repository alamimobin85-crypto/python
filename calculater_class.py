class Calculater:
    def __init__(self,number1,number2):
        self.number1 = number1
        self.number2 = number2

    def sum(self):
        return self.number1 + self.number2

    def minus(self):
        return self.number1 - self.number2

    def multiply(self):
        return self.number1 * self.number2

    def div(self):
        if self.number2 == 0:
            return ("صفر در مخرج قابل قبول نیست!!")
        else:
            return self.number1 / self.number2

    def pow(self):
        return self.number1 ** self.number2

    def sqrt(self):
        if self.number2 > 0 and self.number1 >= 0:
            return self.number1 ** (1 / self.number2)
        else:
            return "در وارد کردن فرجه یا عبارت زیر رادیکالی خود دقت فرمایید"

    def mod(self):
        if self.number2 == 0:
            return ("صفر در مخرج قابل قبول نیست!!")
        else:
            return self.number1 % self.number2

    def Quotient(self):
        if self.number2 == 0:
            return ("صفر در مخرج قابل قبول نیست!!")
        else:
            return self.number1 // self.number2

def manue():
    print("برای جمع علامت + وارد کنید")
    print("برای تقسیم علامت - وارد کنید")
    print("برای ضر ب علامت * وارد کنید")
    print("برای تقسیم علامت / وارد کنید")
    print("برای توان علامت ^ وارد کنید")
    print("برای جذر علامت ⎷ وارد کنید ")
    print("برای پیدا کردن باقی مانده علامت ٪ وارد کنید")
    print("برای پیدا کردن تقسیم صحیح علامت // وارد کنید")




manue()

number1 = int(input("عدد اول خود را وارد کنید: "))
operator = input("عملگر خود را وارد کنید : ")
number2 = int(input("عدد دوم خود را وارد کنید: "))

cal = Calculater(number1,number2)

if operator == "+":
    print(cal.sum())

if operator == "-":
    print(cal.minus())

if operator == "*":
    print(cal.multiply())

if operator == "/":
    print(cal.div())

if operator == "^":
    print(cal.pow())

if operator == "⎷":
    print(cal.sqrt())

if operator == "%":
    print(cal.mod())

if operator == "//":
    print(cal.Quotient())
