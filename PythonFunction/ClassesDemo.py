class Myclass:
    def m1(self):
        print("Hello")
    def __init__(self):
        print("Constructor is callled")

obj=Myclass()
obj.m1()

class Myclass2:
    def values(self,val1,val2):
        print(val1)
        print(val2)
        self.val1=val1
        self.val2=val2
    def add(self):
        print(self.val1+self.val2)

obj1=Myclass2()
obj1.values(10,20)
obj1.add()



class Myclass3:
    def m1(self):
        print("Hello")
        self.m2(100)

    def m2(self,a):
        print("m2")

obj3=Myclass3()
obj3.m1()


class Myclass4:
    name="Kumar"
    def __init__(self,name):
        print(name)

obj4=Myclass4("Darshan")
    