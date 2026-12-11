#infinite loop 
#i=1
#while (i<=10):
#   print(i)

#printing 1 to 10 numbers by using while loop
"""i=1
while (i<=10):
    print(i)
    i+=1

#to print the numbers until zero gets printed
i=int(input("enter the number:"))
while (i != 0):
    print(i)
    i=int(input("enter the number:"))

print("you entered zero.")


#basic logic
#question no 1
#Print all numbers from 1 to 20 using a while loop. 
i=1
while (i<=20):
    print(i)
    i+=1

#question no 2
#Print numbers from 50 to 1 in reverse order. 
n=50
while(n>=1):
    print(n)
    n-=1

#question 3
# Print all even numbers between 1 and 100
num=2
while(num <=100):
    print(num)
    num+=2

#question no 4
#Take a number from the user and print it  multiplication table up to 10
n=int(input("enter the number:"))
i=1
multi=1
while (i<=10):
    multi=n*i
    print(multi)
    i+=1

#question no 5
#Calculate the sum of all numbers from 1 to N, where N is entered by the user
n=int(input("enter the number:"))
i=1
sum=0
while(i<=n):
    sum=sum+i
    i+=1
print(sum)

#level 2
#question no 6
# Take a number N and calculate the sum of all even numbers from 1 to N. 
n=int(input("enter the number:"))
i=1
sum=0
while(i<=n):
    if(i%2 == 0):
        sum=sum+i
    i+=1
print(sum)


#question no 7
#Take an integer from the user and count how many digits it contains. Example: 58392 → Output: 5 
n=int(input("enter the number :"))
count=0
while n>0:
    n=n//10
    count+=1
print(count)

#question no 8
#Reverse a Number: Reverse the digits of a given number. Example: 12345 → Output: 54321 
num=int(input("enter the three digit number:"))
reverse=0
while (num > reverse):
    first=num//100
    second=(num//10)%10
    third=(num%10)
    reverse=third*100+second*10+first
print(reverse)


#question no 9
#Calculate the sum of all digits of a given number. Example: 456 → Output: 15 
n=int(input("enter the three digit number:"))
total=0
while(n>0):
    digit=n%10
    total+=digit
    n=n//10
print(total)

#question no 11
#Calculate the power of a number without using the ** operator. Example: Base = 2, Power = 5 → Output: 32 
base=int(input("enter the base:"))
exponent=int(input("enter the exponent:"))
total=1
while(exponent != 0):
    total*=base
    exponent-=1
print(total)

#question no 12
#calculate a factorial of a number using while loop
n=int(input("enter the number:"))
factorial=1
i=1
while (i<=n):
    factorial*=i
    i+=1


#question no 13
#pallindrome number or not
num=int(input("enter the three digit number:"))
reverse = 0
while num>reverse:
    hun=num//100
    tenth=(num//10)%10
    unit=num%10
    reverse=unit*100+tenth*10+hun

if(reverse == num):
    print("pallindrome number",reverse)
else:
    print("not a pallindrome number",reverse)


#question no 14
#Prime Number: Check whether a given number is prime or not using a while loop
n=int(input("enter the number you want to check:"))
i=1
result = 0
while i<= n:
    if n%i == 0:
        result += 1
    i+=1

if result == 2:
    print("prime number",n)
else:
    print("not a prime number",n)



#question no 24
#Number: Check whether a number is an Armstrong number. Example: 153 → 1³ + 5³ + 3³ = 153
num=int(input("enter the three digit number:")) 
sum_num=0
while(num > sum_num):
    hundred=num//100
    tenth=(num//10)%10
    unit=num%10
    sum_num=hundred**3+tenth**3+unit**3

if(sum_num == num):
    print("armstrong number",sum_num)
else:
    print("not an armstrong number",sum_num)


#15. Find the Largest Digit: Find the largest digit in a given number.
#Example: 58329 → Output: 9

#18 Number Guessing Game: Store a secret number in the program. 
# Keep asking the user to guess until the correct number is entered.
number = int(input("enter the number:"))
secret_num=int(input("enter the secret number:"))
while number != secret_num:
    print (number)
    number=int(input("please enter the number correctly:"))

print("you entered secret number",secret_num)

"""

#19. Keep Taking Input: Keep accepting numbers from the user until the user enters 0.
#  At the end, display the sum of all entered numbers.


