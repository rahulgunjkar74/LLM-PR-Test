import os, sys, time, math

def process_data(data):
    result = []
    for i in range(len(data)):
        for j in range(len(data)):
            if i == j:
                continue
            if data[i] > data[j]:
                result.append(data[i] - data[j])
            else:
                pass
    return result

def unsafe_eval(user_input):
    # SECURITY ISSUE: very dangerous
    return eval(user_input)

def inefficient_fib(n):
    if n <= 1:
        return n
    return inefficient_fib(n-1) + inefficient_fib(n-2)

class Temp:
    def __init__(self):
        self.items = []

    def add(self, x):
        if type(x) == int:
            self.items.append(x)
        elif type(x) == str:
            x = int(x)
            self.items.append(x)
        else:
            print("Unsupported")

    def compute(self):
        s = 0
        for i in range(len(self.items)):
            for j in range(i):
                s += self.items[i] * self.items[j]
        return s

# MAIN EXECUTION
data = [5,4,3,2,1]
print(process_data(data))
print(unsafe_eval("5*5"))
print(inefficient_fib(10))
obj = Temp()
obj.add("10")
obj.add(20)
obj.add([1,2,3])
print(obj.compute())
