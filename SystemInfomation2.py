import jdatetime
from pathlib import Path

#متد منو برای گروه ها
def group_menue():
    print("مهندسی شیمی : 125")
    print("مهندسی کامپیوتر‌ : 135")
    print("مهندسی پلمیر : 145 ")

#متد منو
def menue():
    print("برای اضافه کردن دانشجو عدد 1 را وارد کنید")
    print("برای حذف دانشجو عدد 2 را وارد کنید")
    print("برای نمایش همه دانشجوها عدد 3 را وارد کنید")
    print("برای یافتن دانشجوی مورد نظر عدد 4 را وارد کنید ")
    print("برای نمایش تعداد دانشجو ها عدد 5 را وارد کنید")
    print("برای خروج از عملیات عدد 6 را وارد کنید")

#::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

#متد جستجو
def search(a,b):
    w=0
    student_list = []
    student_dict = {}
    match b:
        case 125:
            path = Path("/Users/a/Desktop/taclif/شیمی.txt")
            if path.exists():
                with open("/Users/a/Desktop/taclif/شیمی.txt", "r") as f:
                    r = f.readlines()
                for i in r:
                    student_list.append(eval(i))
                for i in student_list:
                    student_dict.update(i)
                    w = int(student_dict["student_number"])
                    if w == a:
                        print(student_dict)
                        c = True
                        return c
            else:
                print("دانشجویی در این رشته وجود ندارد")

        case 135:
            path = Path("/Users/a/Desktop/taclif/مهندسی کامپیوتر.txt")
            if path.exists():
                with open("/Users/a/Desktop/taclif/مهندسی کامپیوتر.txt", "r") as f:
                    r = f.readlines()
                for i in r:
                    student_list.append(eval(i))
                for i in student_list:
                    student_dict.update(i)
                    w = int(student_dict["student_number"])
                    if w == a:
                        print(student_dict)
                        c = True
                        return c
            else:
                print("دانشجویی در این رشته وجود ندارد")

        case 145:
            path = Path("/Users/a/Desktop/taclif/پلیمر.txt")
            if path.exists():
                with open("/Users/a/Desktop/taclif/پلیمر.txt", "r") as f:
                    r = f.readlines()
                for i in r:
                    student_list.append(eval(i))
                for i in student_list:
                    student_dict.update(i)
                    w = int(student_dict["student_number"])
                    if w == a:
                        print(student_dict)
                        c = True
                        return c
            else:
                print("دانشجویی در این رشته وجود ندارد")

    print("دانشجوی مورد نظر یافت نشد")
    c = False
    return c

#::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

#متد نمایش مشخصات همه دانشجوها
def show():
    students = []
    path = Path("/Users/a/Desktop/taclif/شیمی.txt")
    if path.exists():
        with open("/Users/a/Desktop/taclif/شیمی.txt", "r") as f:
            r = f.readlines()
            for i in r:
                students.append(eval(i))
        print(f"شیمی : {students}")

    students.clear()
    path = Path("/Users/a/Desktop/taclif/مهندسی کامپیوتر.txt")
    if path.exists():
        with open("/Users/a/Desktop/taclif/مهندسی کامپیوتر.txt", "r") as f:
            r = f.readlines()
            for i in r:
                students.append(eval(i))
        print(f"مهندسی کامپیوتر : {students}")

    students.clear()
    path = Path("/Users/a/Desktop/taclif/پلیمر.txt")
    if path.exists():
        with open("/Users/a/Desktop/taclif/پلیمر.txt", "r") as f:
            r = f.readlines()
            for i in r:
                students.append(eval(i))
        print(f"پلیمر : {students}")

#::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

#متد افزودن دانشجو
def add_student(a,b):
    match b:
        case 125:
            with open("/Users/a/Desktop/taclif/شیمی.txt", "a") as f:
               f.write(str(a) + "\n")
            print("افزوده شد")
        case 135:
             with open("/Users/a/Desktop/taclif/مهندسی کامپیوتر.txt", "a") as f:
               f.write(str(a) + "\n")
             print("افزوده شد")
        case 145:
             with open("/Users/a/Desktop/taclif/پلیمر.txt", "a") as f:
               f.write(str(a) + "\n")
             print("افزوده شد")


#::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

#متد حدف دانشجو
def delete(a,b):
    information = []
    information_dict1 = {}
    num = 0
    match b:
        case 125:
            with open("/Users/a/Desktop/taclif/شیمی.txt", "r") as f:
                r = f.readlines()
            for i in r:
                information.append(eval(i))
            for i in information:
                information_dict1.update(i)
                w = int(information_dict1["student_number"])
                if w == a:
                    information_dict1.clear()
                if information_dict1 == {}:
                    information.remove(i)
                    break
                num += 1

            r.pop(num)
            with(open("/Users/a/Desktop/taclif/شیمی.txt", "w")) as f:
                f.writelines(r)
            print("حذف شد")

        case 135:
            with open("/Users/a/Desktop/taclif/مهندسی کامپیوتر.txt", "r") as f:
                 r = f.readlines()
            for i in r:
                 information.append(eval(i))
            for i in information:
                information_dict1.update(i)
                w = int(information_dict1["student_number"])
                if w == a:
                    information_dict1.clear()
                if information_dict1 == {}:
                    information.remove(i)
                    break
                num += 1
            r.pop(num)
            with(open("/Users/a/Desktop/taclif/مهندسی کامپیوتر.txt", "w")) as f:
                f.writelines(r)
            print("حذف شد")

        case 145:
            with open("/Users/a/Desktop/taclif/پلیمر.txt", "r") as f:
                r = f.readlines()
            for i in r:
                information.append(eval(i))
            for i in information:
                information_dict1.update(i)
                w = int(information_dict1["student_number"])
                if w == a:
                    information_dict1.clear()
                if information_dict1 == {}:
                    information.remove(i)
                    break
                num += 1
            r.pop(num)
            with(open("/Users/a/Desktop/taclif/پلیمر.txt", "w")) as f:
                f.writelines(r)
            print("حذف شد")

#::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

#متد نمایش تعداد دانشجو
def show_lenght():
    students = []
    path =  Path("/Users/a/Desktop/taclif/شیمی.txt")
    if path.exists():
        with open("/Users/a/Desktop/taclif/شیمی.txt", "r") as f:
            r = f.readlines()
            for i in r:
                students.append(eval(i))
    path = Path("/Users/a/Desktop/taclif/مهندسی کامپیوتر.txt")
    if path.exists():
        with open("/Users/a/Desktop/taclif/مهندسی کامپیوتر.txt", "r") as f:
            r = f.readlines()
            for i in r:
                students.append(eval(i))

    path = Path("/Users/a/Desktop/taclif/پلیمر.txt")
    if path.exists():
        with open("/Users/a/Desktop/taclif/پلیمر.txt", "r") as f:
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

#گروه ها

#کد گروه شیمی
chemistry = "125"
counter_chemistry = 100
file_co_en = Path("/Users/a/Desktop/taclif/counter_chemistry.txt")
if file_co_en.exists():
    with(open("/Users/a/Desktop/taclif/counter_chemistry.txt", "r")) as f:
        r = f.read()
        if r.isdigit():
            counter_chemistry = int(r)


computer_en = "135"
counter_computer_en = 200
file_co_en = Path("/Users/a/Desktop/taclif/counter_computer_en.txt")
if file_co_en.exists():
    with(open("/Users/a/Desktop/taclif/counter_computer_en.txt", "r")) as f:
        r = f.read()
        if r.isdigit():
            counter_computer_en = int(r)

#کد گروه پلیمر
polimer = "145"
counter_polimer = 300
file_co_en = Path("/Users/a/Desktop/taclif/counter_polimer.txt")
if file_co_en.exists():
    with(open("/Users/a/Desktop/taclif/counter_polimer.txt", "r")) as f:
        r = f.read()
        if r.isdigit():
            counter_polimer = int(r)

gr=0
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
            while True:
                group_menue()
                group = input("Enter your group: ")

                student_number = ""
                if group == "" or len(group)!=3 :
                    print("در وارد کردن مقدار خود دقت کنید")
                elif group.isdigit() == False:
                    print("در وارد کردن فرمت خود دقت کنید")
                else:
                    gr = int(group)
                    break

            information = {"full_name": "", "age": "", "student_number": ""}
            while True:
                full_name = input("Enter your full name: ")
                if full_name == "":
                    print("نام نام خانوادگی خود را وارد کنید")
                elif not all(part.isalpha() for part in full_name.split()):
                    print("در وارد کردن فرمت خود دقت کنید")
                else:
                    full_name = full_name.capitalize()
                    information["full_name"] = full_name.strip()
                    break
            while True:
                age = input("Enter your age: ")
                if age == "" or age.isdigit() == False:
                    print("در وارد کردن فرمت خود دقت کنید")
                elif age <= '0':
                    print("مقدار سن وارد شده صحیح نمیباشد")
                else:
                    information["age"] = age.strip()
                    break
            entrance_year = jdatetime.datetime.today().year
            match gr:
                case 125:
                    student_number = f"{str(entrance_year)}125{str(counter_chemistry)}"
                    counter_chemistry +=1

                case 135:
                    student_number = f"{str(entrance_year)}135{str(counter_computer_en)}"
                    counter_computer_en +=1

                case 145:
                    student_number = f"{str(entrance_year)}145{str(counter_polimer)}"
                    counter_polimer +=1

                case _:
                    print("در وارد کردن کد رشته خود دقت فرمایید")

            information["student_number"] = student_number
            add_student(information,gr)

        # برای حذف دانشجو
        case 2:
            while True:
                group_menue()
                group = input("Enter your group: ")

                student_number = ""
                if group == "" or len(group)!=3 :
                    print("در وارد کردن مقدار خود دقت کنید")
                elif group.isdigit() == False:
                    print("در وارد کردن فرمت خود دقت کنید")
                else:
                    gr = int(group)
                    break
            while True:
                student_number = input("Enter your student number: ")
                if student_number == "" or len(student_number)!=10:
                    print("در وارد کرد مقدار کد دانشجویی دقت فرمایید،باید ده رقمی باشد")
                elif student_number.isdigit() == False:
                    print("نوع فرمت خود دقت کنید")
                else:
                    stu_num = int(student_number.strip())
                    break

            result = search(stu_num,gr)
            if result == True:
                delete(stu_num,gr)
            else:
                print("دانشجویی با این مشخصات وجود ندارد")

        # نمایش دانشجوها
        case 3:
            show()

        # یافتن دانشجوی مورد نظر
        case 4:
            while True:
                group_menue()
                group = input("Enter your group: ")

                student_number = ""
                if group == "" or len(group)!=3 :
                    print("در وارد کردن مقدار خود دقت کنید")
                elif group.isdigit() == False:
                    print("در وارد کردن فرمت خود دقت کنید")
                else:
                    gr = int(group)
                    break

            while True:
                student_number = input("Enter your student number: ")
                if student_number == "" or len(student_number)!=10:
                    print("در وارد کرد مقدار کد دانشجویی دقت فرمایید،باید ده رقمی باشد")
                elif student_number.isdigit() == False:
                    print("نوع فرمت خود دقت کنید")
                else:
                    student_num = int(student_number.strip())
                    break

            search(student_num,gr)

        # چاپ تعداد دانشجو ها
        case 5:
            show_lenght()

        # برای خروج
        case 6:
            with(open("/Users/a/Desktop/taclif/counter_chemistry.txt","w")) as f:
                w = f.write(str(counter_chemistry))
            with(open("/Users/a/Desktop/taclif/counter_computer_en.txt", "w")) as f:
                w = f.write(str(counter_computer_en))
            with(open("/Users/a/Desktop/taclif/counter_polimer.txt", "w")) as f:
                w = f.write(str(counter_polimer))
            exit()
            statuse = False

        case _:
            print("عدد ورودی خارج از دایره انتخاب شماست!در وارد کردن عدد خود دقت فرمایید🙏")
