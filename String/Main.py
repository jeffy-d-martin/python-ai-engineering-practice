apple = '''Hi , my name is jeffy d martin 
           i am 19 years old '''
print(apple)

print("I'm IT Student")

print('i am interest in Backend and Ai Enginner')

print('hi "jeffy" ')


#String accessing

name = "Jeffy D Martin"
#basically the String starts from the 0 to length -1
print(name[1])

print(name[-1])

#the negative index starts for the last of string from -1 , -2 .... -length of the String

#String Slicing

print(name[5 : 8])

print(name[4 :])

print(name[ : 3])

print(name[:])

print(name[::2])

print(name[0:len(name):2])

print(name[4:1:-1])


# excise

name = "FASil"


''' Make the name first three Character small letter'''

first_part = name[:3]

second_part = name[3:len(name)]

first_part = first_part.lower()

print(first_part+second_part)