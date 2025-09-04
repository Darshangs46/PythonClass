class A:
    def m1(self):
        print("this is from class A")

class B(A):
    def m2(self):
        print("this is from class B")  
        super().m1()    

b=B()
b.m2()

class A1:
   a,b=10,30
   def m1(self):
      print("this is from class A1")

class B1(A1):
    x,y=5,15
    def m2(self,i,j):
        print("this is from class B1")
        print(self.x,self.y)
        print(self.a,self.b)
        super().m1()



class A2:
    def __init__(self):
        print("this is from class A2")

class B2(A2):
    def __init__(self):
        print("this is from class B2")
        super().__init__()

bobj=B2()
