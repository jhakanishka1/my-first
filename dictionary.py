#level 1 
#1.Create a dictionary containing your name, age, city and qualification.
#  Print the dictionary
# student={"name":"kanishka jha",
#          "age":23,
#          "city":"jhabua",
#          "qualifictaion":"b tech"}
# print(student)


#2. Create a dictionary of 5 students with their marks.
#Print the marks of a particular student. 
# student={
#     "aarav":98,
#     "mohit":89,
#     "diya":88,
#     "sneha":66,
#     "bhumika":78
# }
# keyss=[]
# values=[]
# for i in student:
#     keyss.append(i)
# for key in keyss:
#     values.append(student[key])
# print("the specific keys are:"keyss[3])
# print(values[3])


#3. Add a new key called `"salary"` to an existing employee dictionary. 
# employee={
#     "name":"mohit dubey",
#     "company":"infosys"
# }
# print("before salary:",employee)
# employee["salary"]=90000
# print("after salary:",employee)


#4.update the age of a student from 20 to 25
# student={
#     "name":"prashshti jain",
#     "age":20,
#     "phone no":9932190123,
# }
# print("before updation:",student)
# student["age"]=25
# print("after updation:",student)

#5.Delete a particular key from a dictionary using `del`
# student={
#     "name":"sarthak aggarwal",
#     "age":34,
#     "city":"jaipur",
#     "phone no":8789777777
# }
# print("before deleting:",student)
#del student["city"]
# print("after deleting:",student)


#6.Check whether the key `"email"` exists in a dictionary.
# employee={
#     "name":"neha sharma",
#     "age":25,
#     "mail":"shramaneha@gmail.com",
#     "contact no":9898989898
#     }
#print(employee)
# if "mail" not in employee:
#     print("e-mail do not exists")
# else:
#     print("e-mail exists")


#7. Print all the keys of a dictionary using a `for` loop. 
# employee={
#     "name":"abc",
#     "age":25,
#     "city":"indore"
# }
# for i in employee:
#     print(i)


#8.Print all the values of a dictionary using a `for` loop. 
# dictionary={
#     "name":"abc",
#     "age":23,
#     "city":"jaipur",
#     "contact no":9876543210
# }
# keyss=[]
# values=[]
# for i in dictionary:
#     keyss.append(i)
# for key in keyss:
#     values.append(dictionary[key])
# print(values)


#9.Count the total number of key-value pairs without using `len()`
# marks={"physics":78,
#        "chemistry":99,
#        "maths":88,
#        "english":66,
#        "hindi":90,
#        }
# count=0
# keyss=[]
# for i in marks:
#     keyss.append(i)
#     count+=1
# print("total number of key-value pairs are:",count)


#10. Find the sum of all values in a dictionary without using `sum()`. 
# dictionary={"value1":99,
#             "value2":34,
#             "value3":44,
#             "value4":80,
#             "value5":77,
#             "value6":33,
#             "values7":97
#             }
# keyss=[]
# values=[]
# sum=0
# for i in dictionary:
#     keyss.append(i)
# for key in keyss:
#     values.append(dictionary[key])
# print(values)
# for value in values:
#     sum+=value
# print(sum)


#11.Count how many values are even and how many are odd.
# dictionary={"value1":99,
#             "value2":34,
#             "value3":44,
#             "value4":80,
#             "value5":77,
#             "value6":33,
#             "values7":97}
# keyss=[]
# values=[]
# count_even=0
# count_odd=0
# for i in dictionary:
#     keyss.append(i)
# for key in keyss:
#     values.append(dictionary[key])
# print(values)  #we have added all values onto the list
# for value in values:
#     if(value%2 == 0):
#         count_even+=1
#     else:
#         count_odd+=1
# print("the total number of values are even:",count_even)
# print("the total number of values are odd:",count_odd)


#12.Given a dictionary of 5 students and their marks, print only those students who scored more than 60. 
# student={
#     "arnav":67,
#     "sneha":78,
#     "muskan":88,
#     "mohit":54,
#     "aarav":60
# }
# for name in student:
#     if(student[name] > 60):
#         print(name,student[name])

# Find the highest value in a dictionary.
# values ={"value1":17,
#             "value2":34,
#             "value3":44,
#             "value4":50,
#             "value5":37,
#             "value6":33,
#             "values7":22
#             }
# highest=0

# for i in values:
#     if values[i] > highest:
#         highest=values[i]
# print(highest)


#13. Find the lowest value in a dictionary. 
# values ={"value1":17,
#             "value2":34,
#             "value3":44,
#             "value4":50,
#             "value5":37,
#             "value6":33,
#             "values7":22
#             }
# smallest=0
# for i in values:
#     print(values[i])
#     for j in values:
#         if(values[i] > values[j]):
#             values[]

#14.Create a dictionary containing numbers from 1 to 10 as keys and their squares as values
# number={
#     1:1,
#     2:4,
#     3:9,
#     4:16,
#     5:25,
#     6:36,
#     7:49,
#     8:64,
#     9:81,
#     10:100
# }
# print(number)


#15.Count how many students have scored more than 75
# student={
#     "manya":76,
#     "sagar":66,
#     "pooja":80,
#     "reena":55,
#     "bani":89,
# }
# count=0
# for name in student:
#     if(student[name] > 75):
#         count+=1
#         print(name,student[name])

# print(count)


#16Print only those keys whose values are greater than 50
# values={
#     "values1":88,
#     "values2":45,
#     "values3":51,
#     "values4":44,
#     "values5":77,
#     "values6":65
# }
# for name in values:
#     if(values[name] > 50):
#         print(name)