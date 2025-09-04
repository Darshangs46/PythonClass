global_var=12

def func():
    Local_var=10
    print("Local variable:",Local_var)
    print("Global variable",global_var)

func()
print("Global variable",global_var)
 