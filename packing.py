from traceback import print_last


my_tuple = (1,2,3,4,5)

#a,b,c,d,e = my_tuple

print(*my_tuple)



def print_my_name(*name):
    print(*name)
   
print_my_name("ahmed", "egypt", 25)



def sum_all(*numbers):
    return sum(*numbers)


print(sum_all([1,2,3,4,5]))
