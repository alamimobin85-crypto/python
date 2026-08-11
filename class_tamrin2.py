class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def add(self,a):
        dic1 = {"name":self.name,"age":self.age}
        a.append(dic1)
        return a

    def remove(self,a):
        for i in a:
            dic1 = {}
            dic1.update(i)
            if self.name == dic1["name"] and self.age == dic1["age"]:
                a.remove(i)
                return a

    def statuse(self,num):
        if num >=10:
            print("قبول")
        else:
            print("مردود")

    def len(self,a):
        count = len(a)
        return count


list = []

stu_1 = Student("Mobin","20")
list = stu_1.add(list)

stu_2 = Student("Zahra","19")
list = stu_2.add(list)

stu_3 = Student("Mahdi","20")
list = stu_3.add(list)

stu_4 = Student("Farzad","23")
list = stu_4.add(list)

print(list)

stu_2.remove(list)
print(list)

print(stu_1.len(list))

stu_3.statuse(9)
stu_4.statuse(20)







