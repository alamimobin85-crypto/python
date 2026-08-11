
from pathlib import Path

def menue():
    print("برای اضافه کردن محصول عدد 1 را وارد کنید")
    print("برای نمایش محصول عدد 2 را وارد کنید")
    print("برای حذف محصول عدد 3 را وارد کنید")
    print("برای یافتن محصول مورد نظر عدد 4 را وارد کنید ")
    print("برای بروزرسانی قیمت ها عدد 5 را وارد کنید")
    print("برای خروج از عملیات عدد 6 را وارد کنید")


class Product:
    def __init__(self):
        pass

    def add(self,name,price):
        product = {}
        product.update({"name":name,"price":price})
        with(open("/Users/a/Desktop/taclif2/product.txt","a")) as file:
            file.write(str(product)+"\n")
        print("افزوده شد")

    def remove(self,a):
        product = {}
        product_list = []
        num = 0
        with(open("/Users/a/Desktop/taclif2/product.txt", "r")) as file:
            r = file.readlines()
        for i in r:
            product_list.append(eval(i))
        for i in product_list:
            product.update(i)
            if product["name"] == a:
                product.clear()
            if product == {}:
                product_list.remove(i)
                break
            num += 1

        r.pop(num)
        with(open("/Users/a/Desktop/taclif2/product.txt", "w")) as file:
            file.writelines(r)

        print("حذف شد")

    def search(self,a):
        product = {}
        product_list = []
        num = 0
        with(open("/Users/a/Desktop/taclif2/product.txt", "r")) as file:
            r = file.readlines()
        for i in r:
            product_list.append(eval(i))
        for i in product_list:
            product.update(i)
            if product["name"] == a:
                return product

        return None

    def show(self):
        path = Path("/Users/a/Desktop/taclif2/product.txt")
        if path.exists():
            with open("/Users/a/Desktop/taclif2/product.txt", "r") as file:
                r = file.readlines()
                print(r)

    def update(self,a,b,c):
        if c["name"] == a:
            c["price"] = b
        pro = Product()
        pro.remove(a)
        pro.add(a,b)

#::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::

statuse = True
while statuse == True:
    pro = Product()
    menue()
    while True:
        choose = input("Please choose your case number: ")
        if choose == "":
            print("بازه کاری خود را انتخاب کنید")
        elif choose.isdigit() == False:
            print("عدد وارد کنید")
        else:
            choose = int(choose)
            break
    match choose:
        case 1:
            name = input("enter the product name: ")
            price = input("enter the product price: ")
            pro.add(name,price)

        case 2:
            pro.show()

        case 3:
            name = input("enter the product name: ")
            pro.remove(name)

        case 4:
            name = input("enter the product name: ")
            w = pro.search(name)
            if w == None:
                print("یافت نشد")
            else:
                print(w)

        case 5:
            name = input("enter the product name: ")
            price = input("enter the product price: ")
            z = pro.search(name)
            if z != None:
                pro.update(name,price,z)
            else:
                print("چنین محصولی وجود ندارد")

        case 6:
            print("موفق باشید")
            statuse = False

        case _:
            print("در انتخاب خود دقت کنید")





