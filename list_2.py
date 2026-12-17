"""
17.Find all numbers that are greater than the average of the list.
number=[22,45,67,56]
b=len(number)
print(b)
sum=0
for i in number:
    sum+=i
average=sum/b
print("the average of the element of list:",average)
for i in number:
    if(average < i):
        print(f"{i} is greater than {average}")



#18.Swap the first and last elements of a list.
list=[4,1,2,3]
temp = list[0]
list[0]=list[-1]
list[-1]=temp
print(list)

#19.Copy all elements of one list into another without using copy().
list=[1,2,3,4]
new_list=[]
for i in list:
    new_list.append(i)
print("the list",list)
print("the new list will be:",new_list)


#20.Find the difference between the largest and smallest elements.
list = [23,45,67,12,11]
largest=list[0]
smallest = list[0]
for i in list:
    if(i>largest):
        largest = i
    elif(i<smallest):
        smallest=i
print(largest)
print(smallest)
difference = largest - smallest
print("the difference between:",difference)

for j in range(i+1,len(list)):
    if(list[i] == list[j]):
        new_list.append(list[i])
print(new_list)
print(list)
difference=list-new_list
print(difference)

#21.Remove duplicate elements from a list without using set().
list=[2,4,8,9,8,6,9,5,4,5,4,2,1,3,1]
new_list=[]
for i in list:
    if i not in new_list:
        new_list.append(i)

print(new_list)


#22.Find the common elements between two lists.
list_1=[1,2,3,4]
list_2=[1,3,4]
common=[]
for i in list_1:
    for j in list_2:
        if(i == j):
            common.append(i)
print(common)

            
#23.Merge two lists into a third list without using extend().
list_1=[1,2,3,4]
list_2=[5,6,7,8]
new_list=[]
for i in list_1:
    new_list.append(i)
for j in list_2:
        new_list.append(j)
print(new_list)


#24.Separate positive and negative numbers into two different lists.
list=[1,3,5,4,-5,-7,6,-1]
negative=[]
positive=[]
for i in list:
    if(i<0):
        negative.append(i)
    else:
        positive.append(i)
print(positive)
print(negative)
    

#25.Move all zeros to the end of the list.
list=[1,0,2,0,4,2,0,3,4,5]
insert = 0
for i in range(len(list)):
    if(list[i] != 0):
        list[insert],list[i]=list[i],list[insert]
        insert+=1
print(list)


#26.Check whether a list is a palindrome.
list=[1,2,1]
if(list == list[::-1]):
    print("pallindrome",list)
else:
    print("not a pallindrome number",list)
    

#27.Find pairs of numbers whose sum is equal to a given target.
#list=[2,1,3,6,7]
#target=9
#for i in range(0,len(list)):
#    for j in range(i+1,len(list)):
#       if(list[i]+list[j] == target):
#            print(list[i],list[j])

            
#28.Find the missing number from a list containing numbers from 1 to N.
#list=[2,4,6,8]
#x=int(input("enter the number which you want check is missing in the list:"))
#if x not in list:
#    print("the number is missing",x)
#else:
#    print("the number is already in the list")

#30.Rotate a list one position to the right.
#list=[1,2,3,4,5,6]
#list[-1],list[0]=list[0],list[-1]
#print(list)


#29.Arrange list elements in ascending order without using sort() (use basic swapping logic).
#list=[7,4,9,2,6,1]
#for i in range(len(list)):
#    for j in range(i+1,len(list)):
#        if (list[i] > list[j]):
#           list[i], list[j] = list[j],list[i]

#print("sorted list:",list)
"""
