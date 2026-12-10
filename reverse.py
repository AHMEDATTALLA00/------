my_list = ["ahmed", "ali", "sara", "john", "doe"]

rev = reversed(my_list)
print(rev)

new_list = []

for ele in rev :
    print(ele)
    new_list.append(ele)
    
print(new_list)




mystring = "ahmed"
rev = reversed(mystring)
print(rev)
for character in rev:
    print(character)