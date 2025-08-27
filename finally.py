def func():
    try:
        a = int(input("enter a index whose value you want to see:"))
        l =[1,2,3,4,4,9]
        print(l[a])
        return 1
    except IndexError:
      print("this index is not present ")
      return 0
    finally:
       print("thats the whole point of me i can be executed even after the reuturn in a funtion otherwise you could have used another print after except")


print("function returned",func())