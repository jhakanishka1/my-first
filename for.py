# for i in range(1,11):
#     if(i%2==0):
#         print("even",i)
#     else:
#         print("odd",i)


# sum=0
# for i in range(1,11):# i will stop at 11 and therefore it will stop the loop
#     sum=sum+i
# print(sum)

# #question 1
# #to print alphabet from a to z
# for i in range(97,123):
#     print(chr(i))

# #question no 3
# #to print the multiplication table of a number
# n=int(input("enter the number:"))
# for i in range(1,11):
#     print(n*i)


# #question no 4
# ##print all natural numbers in reverse order
# n=int(input("enter the maximum natural number:"))
# for i in range(n,0,-1):
#     print(i)

# #question no 5  
# #to find sum of a digit using for loop
# num = input("enter the number:")
# total=0
# for i in num:
#     total+=int(i)
# print("sum of digits:",total)

    
# #to list even number upto n
# n=int(input("enter the number:"))
# for i in range(1,n+2):
#     if(i%2 ==0):
#         print(i)

# #question no 6
# #to print sum of even numbers upto n 
# n=int(input("enter the number:"))
# if(n%2 == 0):
#     even_sum=0
#     for i in range(1,n+1):
#         if(i%2 ==0):
#            even_sum=even_sum+i
#     print(even_sum)
# else:
#     print("odd number")

# #question no 7
# #to print sum of odd numbers to n 
# n=int(input("enter the number:"))
# if(n%2 != 0):
#     odd_sum=0
#     for i in range(1,n+1):
#         if(i%2 != 0):
#             odd_sum=odd_sum+i
#     print(odd_sum)
# else:
#     print("even number")


# #question no 11
# # product of digits of a number
# n=input("enter the number:")
# product=1
# for i in n:
#     product*=int(i)
# print("the product of a digit number will be:",product)


# #question no 14
# #factorial of a number 
# num=int(input("enter the number:"))
# factorial=1
# if(num == 0):
#     print("factorial of zero is :",1)
# elif(num > 0):
#     for i in range(1,num+1):
#         factorial=factorial*i
#     print("the factorial of num will be:",factorial)
# else:
#     print("factorial doesn't exist")


# #question no 15
# #check whether the number is armstrong or not
# num=input("enter the number:")
# power=len(num)
# total=0
# for d in num:
#     total+=int(d)**power

# print("the cube of each digit and its sum:",total)

# if(total == int(num)):
#     print("number is armstrong")
# else:
#     print("number is not armstrong")



# #question no 19
# #to check whether the number is pallindrome or not
# n=int(input("enter the number:"))
# digit=str(n)
# if(n>=1 and n<=9):
#     print(f"{n}is a pallindrome number")
# elif(n>9 and n<=99):
#         for i in digit:
#             unit=int(digit)%10
#             tenth=int(digit)//10
#             reverse=unit*10+tenth
#         if( reverse == n):
#             print(" pallindrome number",reverse)
#         else:
#             print("not a pallindrome number",reverse)
# elif(n>99 and n<1000):
#     for i in digit:
#         hundred=int(digit)//100
#         second=(int(digit)//10)%10
#         ones=int(digit)%10
#         reverse_1=ones*100+second*10+hundred
#     if(reverse_1 == n):
#          print("pallindrome number",reverse_1)
#     else:
#          print("not a pallindrome number",reverse_1)
         

# for i in range(1,6):
#     for j in range(1,6):
#         print(i)
#     print("\n")


# for i in range(1,6):
#     ch=""
#     for j in range(1,6):
#         ch=ch+"*"
#         print(ch)
#     print("\n")

# #right half pyramid
# for i in range(1,6):
#     ch=""
#     for j in range(1,i+1):
#         ch=ch+"*"
#     print(ch)

# #inverted right half pyramid
# for i in range(5,0,-1):
#     ch=""
#     for j in range(1,i+1):
#         ch="*"+ch
#     print(ch)
    
                    
# #left half pyramid
# n=5
# for i in range(1,n+1):
#     print(" "* (n-i) + "*" * i)


# #inverted left half pyramid 
# n=5
# for i in range(n,0,-1):
#     print(" " * (n-i+1) + "*" * i)


# #question no 18
# #write a program to check a enter number is prime or not using for loop
# num=int(input("enter the number:"))
# if(num<0):
#      print("negative numbers are not a prime number")
# elif(num == 1):
#     print("neither prime nor composite number ")
# elif(num == 2):
#     print("prime number")
# else:
#     for i in range(2,num):
#         if(num%i == 0):
#             print("not prime")
#             break

#     else:
#         print("prime number")

# #question no 8.
# #swapfirst and last digit of a number
# num=int(input("enter the number:"))
# digit=str(num)
# for ch in digit:
#     hundred=int(digit)//100
#     tenth=(int(digit)//10)%10
#     unit=int(digit)%10
#     result=unit*100+tenth*10+hundred
# print("swapping of first and last digit of a number :",result)

# #question no 9
# #to find the sum of first and last digit of a number
# num=int(input("enter the number:"))
# digit=str(num)
# for ch in digit:
#     first_digit=int(digit)//100
#     second_digit=(int(digit)//10)%10
#     third_digit=int(digit)%10
#     sum=first_digit+third_digit
# print(sum)


# #question no 10
# #write a program to find first and last digit of a number
# num=int(input("enter the three digit number:"))
# digit=str(num)
# for ch in digit:
#     first_digit=int(digit)//100
#     second_digit=(int(digit)//10)%10
#     third_digit=int(digit)%10
# print("the first digit of a number :",first_digit)
# print("the last digit of a number :",third_digit)


# #question no 21
# #hcf of two number 
# a=int(input("enter the first number:"))
# b=int(input("enter the second number:"))
# if(a<b):
#     smaller=a
# else:
#     smaller=b
# for i in range(1,smaller+1):
#     if a%i == 0 and b%i == 0:
#         hcf=i
# print(hcf)



