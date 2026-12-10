"""#types if list
empty_list=[]
number_list=[1,2,3,4]
mixed_list=[1,2,3,"hello",True]
sequence_list=list(range(10))
print(empty_list)
print(number_list)
print(mixed_list)
print(sequence_list)


#how to print the list
list=[2,56,78,"hello",58,False]
print(list)


#how to print the element of list 
list=[1,23,56,78,456,678,456,345]
for i in list:
    print(i)

#to print the even number in a given list
list=[12,45,66,89,67,22,789,48]
for i in range(len(list)):
    if(list[i]%2 == 0):
        print("even number:",list[i]) 

#question no 1
#1-100 numbers are stored one number is missing how do you find it
list=[1,2,3,4,5,6,7,9,10]
idx=0
x=int(input("enter the number which you want to search:"))
for el in range(0,len(list)):
    if(x == list[el]):
          print("found in list",list[el])
    elif(x != list[el]):
        
        print("number is missing",x)
    else:
        print("the number is out of list")


or

numbers=[1,2,3,4,5,6,7,8,10]
actual_sum=0
expected_sum=10*(10+1)//2
for i in range(len(numbers)):
    actual_sum=actual_sum+numbers[i]


missing_number=expected_sum-actual_sum
print(missing_number)


#to calculate length of an list
list=[23,"hello",44,"world",66,98,True,99]
print(len(list))


#to print the list in reverse order
list=[12,34,56,78,98,65]
for i in range(len(list)-1,-1,-1):
   print(list[i])


#to compare two list is equal in size or not
list_1= [23,45,65,78,65,43,23]
list_2 = [12,67,56,90,44,55,89]
length_1=len(list_1)
length_2=len(list_2)
if(length_1 == length_2):
   print("length are equal",length_1)
else:
   print("length not equal")



#to print all even numbers in list
list=[22,66,45,67,88,90,34,56]
for i in list:
    if(i%2 == 0):
        print("even number",i)


#to print all odd numbers in list
list=[12,45,67,34,58,99,101,56]
for i in list:
    if(i%2 != 0):
        print("odd number",i)

"""

