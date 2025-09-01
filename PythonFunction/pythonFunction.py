def sum(start,end):
    result=0
    for i in range(start,end+1):
        result=result+i
    return result

print(sum(10,20))

def sum1(start,end):
    if (start>end):
        print("Invalid input")
        return
    result=0
    for i in range(start,end+1):
        result=result+i
    return result

print(sum1(20,10))
print(sum1(10,20))


print("_______________________________________________________")

def bigger(a,b):
    if a>b:
        return a,b
    else:
        return b,a
    
print(type(bigger(10,20)))