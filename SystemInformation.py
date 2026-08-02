#متد منو
def menue():
    print("برای اضافه کردن دانشجو عدد ۱ را وارد کنید")
    print("برای حذف دانشجو عدد ۲ را وارد کنید")
    print("برای نمایش همه دانشجوها عدد ۳ را وارد کنید")
    print("برای یافتن دانشجوی مورد نظر عدد ۴ را وارد کنید ")
    print("برای نمایش تعداد دانشجو ها عدد ۵ را وارد کنید")
    print("برای خروج از عملیات عدد ۶ را وارد کنید")

#::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

#متد جستجو
def search(a):
    w=0
    student_list = []
    student_dict = {}
    with open("/Users/a/Desktop/taclif/information.txt", "r") as f:
        r = f.readlines()
        for i in r:
            student_list.append(eval(i))
    for i in student_list:
        student_dict.update(i)
        w = int(student_dict["student_number"])
    if w==a:
        print(student_dict)
    else:
        print("دانشجوی مورد نظر یافت نشد")

#::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

#متد نمایش مشخصات همه دانشجوها
def show():
    students = []
    with open("/Users/a/Desktop/taclif/information.txt", "r") as f:
        r = f.readlines()
        for i in r:
            students.append(eval(i))
    print(students)

#::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

#متد افزودن دانشجو
def add_student(a,b,c):
    information = {"full_name": "", "age": "", "student_number": ""}
    information.update(full_name = a,age = b,student_number = c)
    with open("/Users/a/Desktop/taclif/information.txt", "a") as f:
        f.write(str(information) + "\n")

#::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

#متد حدف دانشجو
def delete(a):
    information = []
    information_dict1 = {}
    information_dict2 = {}
    num = 0
    with open("/Users/a/Desktop/taclif/information.txt", "r") as f:
        r = f.readlines()
        for i in r:
            information.append(eval(i))
    for i in information:
        information_dict1.update(i)
        w = int(information_dict1["student_number"])
        if w==a:
            information_dict1.clear()
        if information_dict1 == {}:
            information.remove(i)
            break
        num += 1

    for i in information:
        information_dict2.update(i)
        print(information_dict2)
    r.pop(num)
    with(open("/Users/a/Desktop/taclif/information.txt", "w")) as f:
        f.writelines(r)

#::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

#متد نمایش تعداد دانشجو
def show_lenght():
    students = []
    with open("/Users/a/Desktop/taclif/information.txt", "r") as f:
        r = f.readlines()
        for i in r:
            students.append(eval(i))
    print(len(students))
#::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

#برای خروج
def exit():
    print("موفق باشید!✌️")


#::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

#بدنه کد
menue()

statuse = True
while statuse==True:
    chose = int(input("enter the number:"))
    match chose:

        # برای اضافه کردن
        case 1:
            full_name = input("Enter your full name: ")
            age = int(input("Enter your age: "))
            student_number = int(input("Enter your student number: "))
            add_student(full_name, age, student_number)


        # برای حذف دانشجو
        case 2:
            student_number = int(input("Enter your student number: "))
            delete(student_number)


        # نمایش دانشجوها
        case 3:
            show()

        # یافتن دانشجوی مورد نظر
        case 4:
            student_number = int(input("Enter your student number: "))
            status = search(student_number)

        # چاپ تعداد دانشجو ها
        case 5:
            show_lenght()


        # برای خروج
        case 6:
            exit()
            statuse = False

        case _:
            print("عدد ورودی خارج از دایره انتخاب شماست!در وارد کردن عدد خود دقت فرمایید🙏")
