class Emp:
    def __init__(self,empid,ename,esal):
        self.empid=empid
        self.ename=ename
        self.esal=esal
        self.display()
    
    def display(self):
        print("EmpId:{}, EmpName:{}, EmpSal{}".format(self.empid,self.ename,self.esal))

obj=Emp(101,"Darshan",56000)
