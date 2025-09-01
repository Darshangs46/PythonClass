# friends={'tom':'11122',
#          'jerry':'434343',
#          'spyke':'3428'}
# print(friends)

# print(friends['tom'])
# friends['bob']='9430'
# print(friends)

# friends['bob']=24343
# print(friends)

# del friends['bob']

# for x in friends:
#     print(x,":",friends[x])
#-------------------------------------
# values={'a':'100',
#         'b':'200',
#         'c':'300'}

# for k in values:
#     print(k,":",values[k])

# print(len(values))
#-------------------------------------------
# d1={'mike':'32',
#     'john':'45',
#     'jane':'29'}
# d2={'bob':'12',
#     'alice':'65',
#     'charlies':'67'}

# print(d1==d2)
# print(d1!=d2)

friends={'tom': '11122',
         'jerry': '434343',
         'spyke': '3428'}
print(friends.popitem())
print(friends)
#print(friends.clear())
print(friends)
print(friends.keys())
print(friends.values())
print(friends.get('tom'))
print(friends.pop("jerry"))