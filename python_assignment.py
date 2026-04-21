# Complete Python Assignment (Theory + Practical)

# -------------------- THEORY --------------------

# 1. Function vs Method
def add(a, b):
    return a + b

class A:
    def show(self):
        print("Hi")

# 2. Arguments vs Parameters
def example(a, b):  # parameters
    return a + b

example(2, 3)  # arguments

# 3. Ways to define/call
def func(x=5):
    return x

# 4. return statement
def add_return(a, b):
    return a + b

# 5. Iterable vs Iterator
lst = [1, 2, 3]
it = iter(lst)
next(it)

# 6. Generator
def gen():
    yield 1

# 7. Advantages: memory efficient

# 8. Lambda
square = lambda x: x * x

# 9. map()
mapped = list(map(lambda x: x * 2, [1, 2, 3]))

# 10. map vs filter vs reduce
from functools import reduce
mapped = list(map(lambda x: x * 2, [1,2,3]))
filtered = list(filter(lambda x: x % 2 == 0, [1,2,3,4]))
reduced = reduce(lambda x, y: x + y, [1,2,3,4])

# 11. Reduce internal working example:
# [47,11,42,13]
# Step1: 47+11=58
# Step2: 58+42=100
# Step3: 100+13=113


# -------------------- PRACTICAL --------------------

# 1. Sum of even numbers
def sum_even(lst):
    return sum(x for x in lst if x % 2 == 0)

# 2. Reverse string
def reverse(s):
    return s[::-1]

# 3. Squares list
def squares(lst):
    return [x*x for x in lst]

# 4. Prime check
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

# 5. Fibonacci Iterator
class Fib:
    def __init__(self, n):
        self.n = n
        self.a = 0
        self.b = 1
        self.i = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.i >= self.n:
            raise StopIteration
        self.a, self.b = self.b, self.a + self.b
        self.i += 1
        return self.a

# 6. Power of 2 generator
def power2(n):
    for i in range(n):
        yield 2**i

# 7. File generator
def readfile(f):
    with open(f) as file:
        for line in file:
            yield line

# 8. Sort tuples
lst = [(1,3),(2,1)]
lst.sort(key=lambda x: x[1])

# 9. Celsius to Fahrenheit
temps = [0, 10]
fahrenheit = list(map(lambda c: (c * 9/5) + 32, temps))

# 10. Remove vowels
s = "hello"
no_vowels = ''.join(filter(lambda x: x not in 'aeiou', s))

# 11. Book shop problem
orders = [[1,20,3],[2,50,1]]
result = list(map(lambda x: (x[0], x[1]*x[2] + 10 if x[1]*x[2] < 100 else x[1]*x[2]), orders))

print("Assignment Loaded Successfully")
