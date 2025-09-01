
"""i,j=5,10 #global variables
class MyClass:
    a,b=10,20 #class variables
    def add(self,x,y): #x and y are local variables
        print("additin i s:",x+y)
        print("Addittion of clas varibles:",self.a+self.b)
        print("Addtitio of Gloabal varibles :",i+j)

mc=MyClass()
mc.add(100,200)"""

a,b=5,10 #global variables
class MyClass:
    a,b=10,20 #class variables
    def add(self,a,b): #x and y are local variables
        print("additin i s:",a+b)
        print("Addittion of clas varibles:",self.a+self.b)
        print("Addtitio of Gloabal varibles :",globals()['a']+globals()['b'])

mc=MyClass()
mc.add(100,200)

print("___________________multiple objects_________________________")

class myClass3:
    def display(self):
        print("Good Morninf")
mc1=myClass3()
mc2=myClass3()
mc3=myClass3()
mc1.display()
mc2.display()
mc3.display()