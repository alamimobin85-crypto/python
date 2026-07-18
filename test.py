#برنامه ای بنویسید که کاربر اطلاعات شخصی خود را نوشته و چاپ کند و با استفاده از سن طرف عملگر های ریاضی را پیاده سازی کرده و چاپ کنید سپس یک شرط تعریف کرده و سن و اسم فرد را برسی کند و پیام ان را چاپ کنید

first_name = input("نام خود را وارد کنید : ")

last_name = input("نام خانوادگی خود را وارد کنید : ")

age = int(input("سن خود را وارد کنید : "))

nationalityـnumber = input("کد ملی خود را وارد کنید : ")

phone_number = input("شماره تلفن خود را وارد کنید : ")

sum = age+age

subtraction = age-age

multiplication = age*age

division = age/age

submultiple = age//2

power = age**age


if len(first_name)>=3 and len(last_name)>=3:
    print(first_name , last_name )
else:
    print("نام وارد شده صحیح نمیباشد")

if age>=18:
    print(age ," : سن مجاز است")
else:

    print(age ," : سن غیر مجاز است ")

n_Eligible = False

if len(nationalityـnumber)==10:
    n_Eligible = True
else:
    n_Eligible = False

print(nationalityـnumber , ":" , n_Eligible )

p_Eligible = False
if len(phone_number)==11:
    p_Eligible = True

else:
    p_Eligible = False

print(phone_number , ":" , p_Eligible )

print(sum)
print(subtraction)
print(multiplication)
print(division)
print(submultiple)
print(power)









