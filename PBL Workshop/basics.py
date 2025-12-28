def lambdaFunction():
    l = [4, 5 ,6, 7, 8]

    add = lambda a : "is Even" if a % 2 == 0 else "is Odd"

    for i in l:
        res = add(i)
        print(i, res)

def findPrimes():
    start = int(input("Enter number 1: "))
    end = int(input("Enter number 2: "))

    def isPrime(n):
        for i in range (2, n):
            if(n % i == 0):
                return False
        return True

    l = []
    for i in range (start, end + 1):
        if(isPrime(i)):
            l.append(i)
    print(l)

def filterData():
    l = [1, 2, 3, 4, 5]
    lst = filter(lambda n : n % 2 == 0, l)
    print(list(lst))

def mapData():
    l = [1, 2, 3, 4, 5]

    lst1 = []
    for i in l:
        lst1.append(i * i)

    lst2 = map(lambda n : n * n, l)
    print(list(lst2))

from functools import reduce
def reduceData():
    l = [1, 2, 3, 4, 5]
    lst = reduce(lambda a, b : a + b, l)
    print(lst)

