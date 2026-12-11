import time

name = input("Enter the Name : ")

print("Hello " ,"ABD" , "Virat" ,  sep= " " , end = name )
mark = 2.57
print(f"Hi my name : {name} and the mark {mark:.1f}")

print("Pricessing...." , flush=True)
time.sleep(5)
print("Sucessfully")