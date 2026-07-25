#فاکتوریل و فیبو را فور ها بنویسید

#محاسبه فاکتوریل
foctoriel = 1
number_fo = int(input())
for i in range(1,number_fo+1):
    foctoriel = foctoriel * i
print("فاکتوریل عدد",number_fo,"=",foctoriel)

#محاسبه فیبوناچی
number_fi = int(input())
a = 0
b = 1
print(a)
print(b)
c = 0
for i in range(1,number_fi+1):
    c = a+b
    print(c)
    a = b
    b = c