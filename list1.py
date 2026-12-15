#basic logic
"""
#1.	Create a list of 10 numbers and print all elements using a loop.
list=[1,2,3,4,5,6,7,8,9,10]
for number in list:
    print(number)


#2.Find the sum of all elements in a list.
list=[22,33,64,95,11]
sum=0
for num in list:
    sum+=num
print(sum)

#3.	Find the average of all numbers in a list.
list=[2,4,7,9]
sum = 0
b=len(list)
print("the length of list:",b)
for i in list:
    sum+=i
average=sum/b
print("sum:",sum)
print("the average of list:",average)


#4.	Count how many even and odd numbers are present in a list.
list=[2,5,6,9,11,12,33]
count_even=0
count_odd=0
for i in list:
    if(i%2 == 0):
        count_even+=1
    else:
        count_odd+=1

print("the total even number:",count_even)
print("the total odd number:",count_odd)


#5.	Find the largest element in a list.
num=[2,3,1,7,6]
largest=num[0]
for i in num:
        if(i>largest):
            largest=i
print("the largest:",largest)

#6.	Find the smallest element in a list.
nums=[4,5,1,3,8,2]
smallest=nums[0]
for i in nums:
print("the smallest number in a list:",smallest)

#7.	Count how many positive, negative, and zero values are present.
nums=[6,-1,3,0,-5,0,9,-8,-13]
count_positive=0
count_negative=0
count_zero=0
for i in nums:
    if(i==0):
        count_zero+=1
    elif(i>0):
        count_positive+=1
    else:
        count_negative+=1
print("total positive numbers in a list:",count_positive)
print("total zeroes in a list:",count_zero)
print("total negative in a list:",count_negative)


#8.	Print all elements of a list in reverse order using a loop.
number=[12,45,33,21,78,65,9,90]
for i in range(len(number)-1,-1,-1):
    print(number[i])


#9.	Find the sum of elements at even indexes and odd indexes separately
my_list=[23,44,15,66,34,11,89,56]
sum_even=0
sum_odd=0
for i in my_list:
    if(i%2 == 0):
        sum_even+=i
    else:
        sum_odd+=i
print("the sum of elements at even indexes:",sum_even)
print("the sum of elements at odd indexes:",sum_odd)


#10.Search for a given number in a list and print its position.
my_list=[34,12,56,44,89,56]
target=int(input("enter the number to search:"))
for i in range(len(my_list)):
    if(my_list[i] == target):
        print(f"the {target} element at index:",i+1)
    else:
        print(f"the {target} not found")    

#logical thinking
#11.Find the second-largest number in a list.
list=[1,2,3,4,5]
largest = -1
second_largest = -1
for i in list:
    if(i > largest):
        second_largest =largest
        largest = i
    elif i > second_largest and i != largest:
        second_largest = i
print("second largest:",second_largest)

#12.Find the second-smallest number in a list.
list=[6,5,3,6,8]
smallest = 10
second_smallest = 10
for i in list:
    if ( i < smallest):
        second_smallest = smallest
        smallest = i
    elif(i<second_smallest and i != smallest):
        seond_smallest = i
print("the second smallest:",second_smallest)

#13.Create a new list containing only even numbers from the original list.
list=[22,67,33,78,99,116,45,66,82]
even_numbers=[]
for i in list:
    if(i%2 == 0):
        even_numbers.append(i)
print(even_numbers)


#14.Create a new list containing squares of all numbers.
number=[2,3,4,5]
square=[]
for i in number:
    square.append(i**2)
print("the squares of number:",square)


#15.Count how many times a given number occurs in a list.
list=[2,1,1,3,2,3,1,2,1,4,3,2,1]
target=int(input("enter the number you want to search:"))
count=0
for i in list:
    if(target == i):
        count+=1
    else:
        print("number not in a list")
print(f"the total number of {target}:",count)
"""

    

        

        
        

