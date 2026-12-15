 # Generator banane ke liye yield use hota hai.

def my_generator():
    for i in range(500):
        yield i 

gen = my_generator()
# print(next(gen))        
# print(next(gen))        
# print(next(gen))   
for j in gen :
    print(j)     


def my_generator():
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5

for value in my_generator():
    print(value)    
