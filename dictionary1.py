# Find the student who has the highest marks. 
# student={
#     "john":76,
#     "kate":66,
#     "siya":90,
#     "maya":48,
#     }
# highest=0
# top_student=" "
# for key in student:
#     if(student[key] > highest):
#         highest=student[key]
#         top_student = key
# print("the student who got highest marks is",top_student,"with marks",highest)

#         markss[key]=highest[key]

# print(highest)

#Find the second-highest value in a dictionary without sorting
# dict_1={
#     "a":34,
#     "b":22,
#     "c":66,
#     "d":65
# }
# highest=-1
# second_highest=-1
# for key in dict_1:
#     value = dict_1[key]
#     if(value > highest):
#         second_highest = highest
#         highest = value
#     elif(value > second_highest and value != highest):
#         second_highest = highest
# print("the second largest values is:",second_highest)


#Find the second-lowest value in a dictionary
# numbers={
#     "values1":34,
#     "values2":76,
#     "values3":56,
#     "values4":80,
#     "values5":67,
#     "values6":23,
#     "values7":45,
#     "values8":56,
#     "values":87,
# }
# values=[]
# for num in numbers:
#     values.append(numbers[num])
# print(values)
# lowest=values[0]
# second_lowest = None
# for i in values:
#     if i < lowest:
#         second_lowest = lowest
#         lowest = i
#     elif i > lowest:
#         if second_lowest == None or i < second_lowest:
#             second_lowest = i
# if second_lowest == None:
#     print("the the numbers in values are same")
# else:
#     print("second_lowest number is:",second_lowest)



#Create a new dictionary containing only those elements whose values are greater than 50
# values={
#     "values1":34,
#     "values2":76,
#     "values3":56,
#     "values4":80,
#     "values5":67,
#     "values6":23,
#     "values7":45,
#     "values8":56,
#     "values":87,
# }
# greater={}
# for key in values:
#     if(values[key] > 50):
#         greater[key] = values[key]
# print(greater)


#Given two dictionaries, print the keys that are common in both
# dict_1={
#     "a":12,
#     "b":34,
#     "c":40
# }
# dict_2={
#     "c":45,
#     "d":44,
#     "b":22
# }
# for key in dict_1:
#     if key in dict_2:
#         print(key)


#Print each key and its corresponding value
# dictionary={
#     "a":33,
#     "b":45,
#     "c":12,
#     "d":44,
#     "e":67,
#     "f":50
# }
# for key in dictionary:
#     print(key,":",dictionary[key])


#Count how many values are divisible by both 3 and 5. 
# dict_1={
#     "a":4,
#     "b":6,
#     "c":25,
#     "d":57,
#     "e":15,
#     "f":30,
#     "g":45,
#     "h":150,
# }
# count=0
# for key in dict_1:
#     if(dict_1[key]%3 == 0 and dict_1[key]%5 == 0):
#         count+=1
#         print("the values which are divisible by both 3 and 5 :",dict_1[key])
# print("total number of values that are divisible by 3 and 5:", count)


#Find the difference between the highest and lowest values in a dictionary. 
# dict_1={
#     "value1":23,
#     "value2":43,
#     "value3":11,
#     "value4":55,
#     "value5":50,
#     "values6":76,
#     "values7":67,
# }
# values=[]
# for key in dict_1:
#     values.append(dict_1[key])
# highest=values[0]
# smallest=values[0]
# for i in values:
#     if(i > highest):
#         highest=i
#     elif(i < smallest):
#         smallest=i

# print("the highest number in the dictionary:",highest)
# print("the smallest value in dictionary:",smallest)
# difference = highest - smallest
# print("the difference between highest and smallest:",difference)


#Swap the keys and values of a dictionary (assume all values are unique and valid as keys
# dict_1={
#      "a":12,
#      "b":23,
#      "c":10,
#      "d":34
# }
# dictionary={}
# for key in dict_1:
#     value =dict_1[key]  
#     dictionary[value] = key
# print("the swapped values in dictionary:",dictionary)


#create a dictionary from two lists:
#  one containing student names and another containing marks. Do not use `zip()`
# names = ["john","kate","allie"]
# marks=[23,45,34]
# my_dict={}
# for ch in range(len(names)):
#     my_dict[names[ch]] = marks[ch]
# print(my_dict) 


#Increase the salary of every employee by 10
# employee={
#     "a":50000,
#     "b":60000,
#     "c":70000,
#     "d":80000,
#     "e":90000,
# }
# for key in employee:
#     salary=employee[key]+(employee[key]*0.10)
#     print(key,":",salary)