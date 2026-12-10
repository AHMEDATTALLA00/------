print(complex (1))
print(float(1))




numbers = [1, 2, 3, 4, 5]


def sum(n):
    return n+n - 1
result = map (sum, numbers[:-1])
print(list(result))






names = ['Ali', 'Ahmed', 'Hassan', 'Hussain', 'Zainab', 'Fatima']
def remove_a(names):
    return names.replace("a", "")
result = map (remove_a, names)
print(list(result))
