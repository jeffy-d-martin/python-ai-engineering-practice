name = "Jeffy"
age = 21
salary = 25000.50
is_student = True

print(type(name))
print(type(age))
print(type(salary))
print(type(is_student))

age = "23"

print(isinstance(age, int))
print(isinstance(age, str))

age = "21"

converted_age = int(age)

print(converted_age)
print(type(converted_age))

price = "99.50"

converted_price = float(price)

print(converted_price)
print(type(converted_price))

age = 21

converted_age = str(age)

print(converted_age)
print(type(converted_age))

accuracy = 95.5

message = "Model accuracy is " + str(accuracy) + "%"

print(message)

print(bool(1))
print(bool(0))
print(bool("Hello"))
print(bool(""))

