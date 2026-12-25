#1. Write a function that prints "Hello, World!".
# def greet():
#     print("hello, world!")

# greet()

#2. Create a function that takes a number and prints whether it is even or odd. 
# def evenOdd(x):
#     if(x%2  == 0):
#         print("even")
#     else:
#         print("odd")

# n=int(input("enter the number:"))
# evenOdd(n)


#3.Write a function that adds two numbers and returns the result. 
# def addition(a,b):
#     return(a+b)
# print(addition(23,40))

#4.Define a function that returns the square of a number. 
# def square(x):
#     return(x**2)
# n=int(input("enter the number:"))
# print(square(n))


#5.Create a function to find the maximum of two numbers
# def maximum(a,b):
#     if(a>b):
#         print(a,"is greater")
#     else:
#         print(b,"is greater")

# a=int(input("enter the a:"))
# b=int(input("enter the b:"))
# maximum(a,b)

#6. Write a function that converts Celsius to Fahrenheit
# def celsius_to_fahrenheit(C):
#     F=(C*9/5)+32
#     print(F)

# n=int(input("enter the temperature in celsius:"))
# celsius_to_fahrenheit(n)
    
#7. Make a function that returns the factorial of a number (using loop)
# def calc_factorial(n):
#     factorial = 1
#     for i in range(1,n+1):
#         factorial*=i
#     print(factorial)
# num=int(input("enter the number of which you want to calculate the factorial:"))
# calc_factorial(num)


#8. Write a function to calculate the area of a rectangle
# def area_of_triangle(b,h):
#     area=1/2*b*h
#     print(area)

# base=float(input("enter the base of a triangle:"))
# height=float(input("enter the height of a triangle:"))
# area_of_triangle(base,height)

#9. Create a function that accepts a name and prints a greeting message
# def greet(name):
#     print("hello",name,"! welcome.")

# greet("kanishka")

#10. Write a function to check if a number is positive, negative, or zero
# def number_check(n):
#     if(n == 0):
#         print("zero")
#     elif(n > 0):
#         print("positive number")
#     else:
#         print("negative number")

# n=int(input("enter the number you want to check:"))
# number_check(n)


#11. Write a function that returns the length of a string
# def length(ch):
#     length=len(ch)
#     print("the length of string is:",length)

# str=input("enter the string:")
# length(str)

#12. Create a function that reverses a string
# def reverse_string(ch):
#     return(ch[::-1])
# str=input("enter the string:")
# print(reverse_string(str))

#13. Define a function to check if a number is prime
# def Is_prime(num):
#     if(n <= 1):
#         print("not prime number")
#     else:
#         for i in range(2,num):
#             if(num%i == 0):
#                 print("not prime")
#                 break
#         else:
#             print("prime")
# n=int(input("enter the number:"))
# Is_prime(n)


#14. Write a function to calculate the sum of first n natural numbers
# def sum_natural(num):
#     sum=0
#     for i in range(1,num+1):
#         sum+=i
#     print(sum)

# n=int(input("enter the number:"))
# sum_natural(n)


#16. Make a function that prints the first 10 Fibonacci numbers
# def fibonacci_number(n):
#    a,b=0,1
#    print(a)
#    print(b)
#    for i in range(2,n):
#       c=a+b
#       a=b
#       b=c
#       print(c)
      
# num=int(input("enter the number of terms:"))
# fibonacci_number(num)


#17. Write a function to check if a string is a palindrome
#=======================================================
#how to reverse a string
# str="kanishka"
# ch=str[::-1]
# print(ch)
#========================================================

# def pallindrome(str):
#     ch=str[::-1]
#     if(str == ch):
#         print("pallindrome")
#     else:
#         print("not a pallindrome")

# string=input("enter the string:")
# pallindrome(string)


#18. Create a function to find the minimum number in a list
# def min(list_1):
#     minimum=list_1[0]
#     for num in list_1:
#         if(num < minimum):
#             minimum = num
#             print(minimum)

# list_2=[8267,388,900]
# min(list_2)


#15.Write a function that multiplies all numbers in a list. 
# def multi_num(list_1): 
#     multi=1
#     for i in list_1:
#         multi*=i
#     print(multi)

# list_2=[25,4]
# multi_num(list_2)


#19. Write a function that returns the average of numbers in a list
# def average(list_1):
#     sum=0
#     for i in list_1:
#         sum+=i
#     average=sum/len(list_1)
#     print(average)

# list_2=[2,3,4,5]
# average(list_2)


#20. Define a function that prints a multiplication table of a given number
# def multiplication(num):
#     for i in range(1,11):
#         table=num*i
#         print(num,"*",i,"=",table)

# n=int(input("enter the number:"))
# multiplication(n)


#21. Write a function that returns the largest of three numbers
# def largest_num(a,b,c):
#     if a>b and a>c:
#         print(a,"is largest")
#     elif b>a and c>a:
#         print(b,"is greater")
#     else:
#         print(c,"is greater")

# num_1=int(input("enter the first number:"))
# num_2=int(input("enter the second number:"))
# num_3=int(input("enter the third number:"))
# largest_num(num_1,num_2,num_3)


#22. Create a function to count the number of vowels in a string
# def count_str(str):
#     count_vowels=0
#     for ch in str:
#         if(ch == "a" or ch =="e" or ch == "i" or ch =="o" or ch == "u"):
#             count_vowels+=1
#     print(count_vowels)

# str_1=input("enter the string:")
# count_str(str_1)


#23. Write a function that checks if a number is Armstrong or not
# def armstrong(num):
#     total=0
#     length=len(num)
#     for i in num:
#         total+=int(i)**length
#     print(total)

#     if(total == int(num)):
#         print("armstrong number")
#     else:
#         print("not an armstrong number")

# number=input("enter the number:")
# armstrong(number)
    

#24. Define a function that takes a list and returns a new list with unique elements
# def new_list(list_1):
#     list_2=[]
#     for num in list_1:
#         if num not in list_2:
#             list_2.append(num)
#     print(list_2)

# list_3=[1,1,2,1,2,3,4,6,8,6,4,5]
# new_list(list_3)


#25. Write a function to calculate simple interest
# def calc_simple_interest(principal,rate,time):
#     simple_interest=principal*rate*time/100
#     print(simple_interest)

# p=float(input("enter the principal:"))
# r=float(input("enter the rate:"))
# t=float(input("enter the time:"))
# calc_simple_interest(p,r,t)


#26. Create a function that converts kilometers to miles
# def kilo_to_mile(value):
#     miles=value*0.62137119
#     print(miles,"miles")

# n=float(input("enter the number in kilometer:"))
# kilo_to_mile(n)
    

#27. Write a function that swaps two numbers
# def swap_number(a,b):
#     a=a+b
#     b=a-b
#     a=a-b
#     print("a:",a)
#     print("b:",b)

# num_1=int(input("enter the a:"))
# num_2=int(input("ente the b:"))
# swap_number(num_1,num_2)


#28. Make a function that returns the sum of digits of a number
# def sum_digit(num):
#     sum=0
#     for i in num:
#         sum+=int(i)
#     print(sum)

# n=input("enter the number:")
# sum_digit(n)


#29. Write a function to count the number of words in a string
# def count_words(str):
#     count=0
#     for ch in str:
#         count+=1
#     print(count)
# str_1=input("enter the string:")
# count_words(str_1)


#31. Write a function that returns the maximum element in a tuple
# def max_element(tuple_1):
#     maximum=tuple_1[0]
    # for i in tuple_1:
    #     if(i > maximum):
    #         maximum = i

#     for i in range(1,len(tuple_1)):
#         if(tuple_1[i]>maximum):
#             maximum = tuple_1[i]
#     print(maximum)

# tuple_2=(1,11,4,6,10)
# max_element(tuple_2)

# tuple_1=(2,3,4,5,10)
# print(tuple_1[0])
# for i in tuple_1:
#     print(i)

#32. Create a function that checks if a character is a vowel
# def vowel(char):
#     if(char == "a" or char == "e" or char == "i" or char == "o" or char == "u" or char =="A" 
#        or char == "E" or char == "I" or char == "O" or char == "U"):
#         print("character is a vowel")
#     else:
#         print("character is consonant")

# character=input("enter the character:")
# vowel(character)

#33. Write a function that calculates compound interest
# def calc_compound(p,r,t):
#     compound_interest=p*(1+r/100)**t-p
#     print(compound_interest)

# principal=float(input("enter the principal:"))
# rate=float(input("enter the rate:"))
# time=int(input("enter the time:"))
# calc_compound(principal,rate,time)


#37. Create a function to check if a year is a leap year
# def leap_year(year):
#     if(year%4 == 0):
#         print(year,"is leap year")
#     else:
#         print(year,"is not a leap year")

# n=int(input("enter the year you want to check:"))
# leap_year(n)


#39. Write a function that converts hours into minutes
# def hours_minutes(hour):
#     minutes=hour*60
#     print(minutes,"min")
# time=float(input("enter the time in hours:"))
# hours_minutes(time)


#40.Make a function to return the cube of a number
# def number_cube(num):
#     cube=num**3
#     print(cube)

# n=int(input("enter the number:"))
# number_cube(n)


#36. Define a function that removes duplicates from a list
# def remove_duplicates(list_1):
#     list_2=[]
#     for i in list_1:
#         if i not in list_2:
#             list_2.append(i)
#     print(list_2)
# list_3=[2,3,4,6,2,8,6,9,7,7,6]
# remove_duplicates(list_3)


#44. Create a function that prints a list in reverse order
# def reverse_list(list_1):
#     reverse=list_1[::-1]
#     print(reverse)

# list_2=[9,3,2,5]
# reverse_list(list_2)


#43. Write a function to calculate perimeter of a circle
# def perimeter_of_circle(radius):
#     peri=2*3.14*radius
#     return peri

# r=float(input("enter the radius of a circle:"))
# print(perimeter_of_circle(r))


#45. Write a function that calculates the power of a number
# def cal_power(b,p):
#     power_num=b**p
#     return power_num

# base=int(input("enter the base number:"))
# exponent=int(input("enter the exponent:"))
# print(cal_power(base,exponent))