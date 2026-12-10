import functools


numbers = [1, 2, 3, 4, 5]
def max(a,b):
    if a > b:
        return a
    else:
        return b
result = functools.reduce(max, numbers)
print(result)