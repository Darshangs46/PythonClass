class Parent:
    name="scott"

class Child(Parent):
    name="David"

cobj=Child()
print(cobj.name)  # Output: David

#Overrring the method

class Bank:
    def roi(Self):
        return 0
    
class ICICI(Bank):
    def roi(self):
        return 7.5
    
obj=ICICI()
print("Rate of interest:",obj.roi())  # Output: Rate of interest: 7.5
  

#Overload the method sachin

