names = ['Ali', 'Ahmed', 'Hassan', 'Hussain', 'Zainab', 'Fatima']
def filter_names(names):
    if len(names) > 4:
        return False
    else:
        return True
result = filter(filter_names, names)

print(list(result))