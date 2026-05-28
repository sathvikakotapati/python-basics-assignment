#Task 1
name = str(input("enter the person name:"))
age = int(input("enter the person age:"))
height_in_metres= float(input("enter the height_in_metres:"))
is_student = age<25

print(name , age ,height_in_metres , is_student)

#Task 2:
print(f"name={name}| age={age}| height_in_metres={height_in_metres}| is_student={is_student}")

#Task 3:
age_in_months = (age*12)
age_in_days = (age*365)
new_age = (age%7)
_age = (age**2)
print("age_in_months:",age_in_months)
print("age_in_days:",age_in_days)
print("new_age:",new_age)
print("_age:",_age)