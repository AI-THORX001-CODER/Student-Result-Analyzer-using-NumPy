
import numpy as np # type: ignore
#input
name = input(" Enter student name :")

id = input (" enter student id  :")

data =input( " enter marks :")
# convert to numpy array
marks= np.array(data.split(','),dtype=float)

# calculations 
total = np.sum(marks)
percentage= np. mean(marks)


if percentage >=90:
    grade="A+"
if percentage>=75:
      grade="A"
if percentage >=60:
     grade = "B" 
if percentage>=50:
     grade = "C"
else:
     grade="FAIL"   


print("\n--- Result ---")
print("Name:", name)
print("Marks:", marks)
print("Total:", total)
print("Percentage:", percentage)
print("Grade:", grade)
         
print("Highest marks:",np.max(marks))
print("lowest marks :",np.min(marks))
print("standard deviation :", np.std(marks))
