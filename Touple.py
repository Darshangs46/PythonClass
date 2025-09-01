# t1=()
# t2=(111,233,4,3,)
# t3=([123,34,5])

# t4=tuple("abc")
# print(t1)
# print(t2)
# print(t3)
# print(t4)

t1=(1,14,59,59)

# print(max(t1))
# print(min(t1))
# print(sum(t1))
# print(len(t1))

for i in t1:
    print(i,end=" ")

print(t1[2:])

print(100 in t1)
print(100 not in t1)