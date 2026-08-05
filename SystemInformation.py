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
def add_student(a):
    with open("/Users/a/Desktop/taclif/information.txt", "a") as f:
        f.write(str(a) + "\n")
    print("افزوده شد")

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
    print("حذف شد")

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

statuse = True
while statuse==True:
    ch = 0
    menue()
    while True:
        chose = input("enter the number:")
        if chose == "":
            print("بازه کاری خود را انتخاب کنید")
        elif chose.isdigit()==False:
            print("عدد وارد کنید")
        else:
            ch = int(chose)
            break

    match ch:

        # برای اضافه کردن
        case 1:
            information = {"full_name": "", "age": "", "student_number": ""}
            while True:
                full_name = input("Enter your full name: ")
                if full_name == "" or full_name.isdigit():
                    print("در وارد کردن فرمت خود دقت کنید")
                else:
                    information["full_name"] = full_name.capitalize()
                    break
            while True:
                age = input("Enter your age: ")
                if age == "" or age.isdigit() == False:
                    print("در وارد کردن فرمت خود دقت کنید")
                elif age <= '0':
                    print("مقدار سن وارد شده صحیح نمیباشد")
                else:
                    information["age"] = age
                    break
            while True:
                student_number = input("Enter your student number: ")
                if student_number == "" or len(student_number)!=10:
                    print("در وارد کرد مقدار کد دانشجویی دقت فرمایید،باید ده رقمی باشد")
                elif student_number.isdigit() == False:
                    print("نوع فرمت خود دقت کنید")
                else:
                    information["student_number"] = student_number.strip()
                    break

            add_student(information)



        # برای حذف دانشجو
        case 2:
            while True:
                student_number = input("Enter your student number: ")
                if student_number == "" or len(student_number)!=10:
                    print("در وارد کرد مقدار کد دانشجویی دقت فرمایید،باید ده رقمی باشد")
                elif student_number.isdigit() == False:
                    print("نوع فرمت خود دقت کنید")
                else:
                    stu_num = int(student_number.strip())
                    break

            delete(stu_num)


        # نمایش دانشجوها
        case 3:
            show()

        # یافتن دانشجوی مورد نظر
        case 4:
            while True:
                student_number = input("Enter your student number: ")
                if student_number == "" or len(student_number)!=10:
                    print("در وارد کرد مقدار کد دانشجویی دقت فرمایید،باید ده رقمی باشد")
                elif student_number.isdigit() == False:
                    print("نوع فرمت خود دقت کنید")
                else:
                    student_num = int(student_number.strip())
                    break
            search(student_num)

        # چاپ تعداد دانشجو ها
        case 5:
            show_lenght()


        # برای خروج
        case 6:
            exit()
            statuse = False

        case _:
            print("عدد ورودی خارج از دایره انتخاب شماست!در وارد کردن عدد خود دقت فرمایید🙏")
