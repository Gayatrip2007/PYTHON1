'''student_dic={
    "roll_no" :12,
    "name" : ram,
    "std" : 9,
    "marks" :90
}
print(student_dic)
roll=student_dic["roll_no"]
roll_get = student_dic.get("roll_no")
print("by using get function roll no=",roll_get)
student_dic["school"]= "saraswati"
print(student_dic)

#getting all keys
allkeys = student_dic.Keys()
print(allkeys)




#getting all values
allValues = student_dic.values()
print(allValues)

for student_key in student_dic.keys():
    print(student_key) '''


student = {
    "Name": "Rahul",
    "Age": 20,
    "Branch": "Computer Engineering"
}

# i) Display complete dictionary
print("Student Details:", student)

# ii) Display student's age
print("Student Age:", student["Age"])

print(student["Age"])

