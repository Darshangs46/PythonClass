f=open("C:\\Dummy\\test.txt","w")
f.write("hello World\n")
f.write("Welcome to Python")
f.close()

f=open("C:\\Dummy\\test.txt","r")
for l in f:
    print(l)
    
print(f.read())
f.close() 

