#List comprehension

numbers = [1, 2, 3, 4, 5]

squares = [number * number for number in numbers]

print(squares)


squares = [number + 1 for number in numbers]

print(squares)

numbers = [1, 2, 3, 4, 5, 6]

even_numbers = [number for number in numbers if number % 2 == 0]

print(even_numbers)

numbers = [10, 20, 30, 40, 50]

print(50 in numbers)