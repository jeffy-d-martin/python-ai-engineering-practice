

def add(a , b):
    return a + b
print(add(3,5))


def square(a = 4):
    return a ** 2

print(square(3))


'''Return the largest number'''

def find_largest(*numbers):
    answer = 0
    for i in numbers:
        if i > answer:
            answer = i
    return answer

print(find_largest(2 ,45 , 66 , 22 , 4))