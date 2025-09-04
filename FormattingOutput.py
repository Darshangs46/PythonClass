name="John"
age=30
salary=50000.50
print(name, age, salary)

#Approach 2
print("Name is :", name)
print("Age is :", age)
print("Salary is :", salary)

#Approach 3 : Usiing % operator
print("Name is : %s age:%d salary:%g" % (name, age, salary))

#Approach 4
print("Name is : {0} age:{1} salary:{2}".format(name, age, salary))
#Approach 5 : Using f-string (Python 3.6+)
txt=f"Nam is : {name} age:{age} salary:{salary}"
print(txt)

print("Darshan is {0} and his age is {1} and salary is {2}".format(name,age,salary))
#Approach 6 : Using f-string with expression


print("Working branch is created")


print(f"Working branch is created with name {name} and age {age} and salary {salary}")