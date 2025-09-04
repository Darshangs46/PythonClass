print("Single - Inheritance Example")
class A:
    def m1(seldf):
        print("m1 method of class A")

class B(A):
    def m2(self):
        print("m2 methind of class B")
aobh=A()
aobh.m1()

bobj=B()
bobj.m1()
bobj.m2()

print("Multi-Level Inheritance Example")
class C(B):
    def m3(self):
        print("m3 method of class C")
cobj=C()
cobj.m1()               

