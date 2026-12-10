dect ={
    "name" : "ahmed",
    "age" : 29 ,
    "city" : "dubai",
    "children" : {
        "name": "nouh",
"wifi" : "yes"
}
}
dect.update({"name": "mohamed"})
copy = dect.copy()
print(copy)
print(dect)
print(dect["children"])
print(dect ["age"])
print(dect.values())
print(dect.keys())
print(dect["children"].keys())
dect.update({"name": "mohamed"})
dect.popitem()
print(dect)