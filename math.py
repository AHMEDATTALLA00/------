class math():

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def maximum(a, b):
        return a if a > b else b

    @staticmethod
    def minimum(a, b):
        return a if a < b else b


@staticmethod
def multiply (a,b):
    return a*b 
print (math.add(1,2))
print (math.maximum(5,6))
print (math.minimum(9,9.5))