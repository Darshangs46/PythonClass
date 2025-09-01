class MyClass:
    def myfunc(self):
        pass
    def display(self,name):
        print("name is :",name)
    
mc=MyClass()
mc.display("Darshan")

class MyClass2:
    def m1(self):
        print("instalce method")
    @staticmethod
    def m2():
        print("sttic metjhod")

mc=MyClass2()
mc.m1()
mc.m2()
              
# Declaring the variabled inside the classs

class MyClass3:
    a,b=10,20
    def add(self):
        print("Addition is:",self.a+self.b)
    
    def mul(self):
        print("Multification:",self.a*self.b)
mc=MyClass3()
mc.add()
mc.mul()
