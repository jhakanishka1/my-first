"""
16. Find the Smallest Digit: Find the smallest digit in a given number. 
n=int(input("enter the number:"))
largest = 9
while n>0:
    digit=n%10
    if(digit < largest):
        largest=digit
    n=n//10
print("the smallest digit will be:",largest)


#18 Number Guessing Game: Store a secret number in the program. 
# Keep asking the user to guess until the correct number is entered.
number = int(input("enter the number:"))
secret_num=int(input("enter the secret number:"))
while number != secret_num:
    print (number)
    number=int(input("please enter the number correctly:"))

print("you entered secret number",secret_num)

#19. Keep Taking Input: Keep accepting numbers from the user until the user enters 0.
#  At the end, display the sum of all entered numbers.

n= int(input("enter the number:"))
sum=0
while (n != 0):
    sum+=n
    n=int(input("enter the number again:"))

print("you entered zero")
print(sum)

#20. Find GCD: Take two numbers and find their Greatest Common Divisor (GCD) using a while loop
a=int(input("enter the a :"))
b=int(input("enter the b :"))
factors = 1
while b!=0:
    a,b=b,a%b
print("GCD:",a)

#21. Without Multiplication: Multiply two positive integers using only addition and a while loop.
#Example: 5 × 4 = 20
a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
result = 0
while b>0:
    result += a
    b-=1
print(result)

#question no 22
#Without Division: Divide two positive integers using repeated subtraction. Display the quotient.
#Example: 17 ÷ 5 → Quotient = 3
a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
result = 0
while a >= b:
    a-=b
    result+=1
print("the quotient :",result)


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

    if (n> 99 and n < 1000):


#Find the Largest Digit: Find the largest digit in a given number. Example: 58329 → Output: 9
n=int(input("enter the number:"))
largest = 0
while n>0:
    digit=n%10
    if(digit > largest):
        print("largest number :",digit)
        largest=digit
    n=n//10
print("the largest digit will be:",largest)


#6. Find the Smallest Digit: Find the smallest digit in a given number. Example: 58329 → Output: 2 
n=int(input("enter the number:"))
largest = 9
while n>0:
    digit=n%10
    if(digit < largest):
        print("smallest number :",digit)
        largest=digit
    n=n//10
print("the smallest digit will be:",largest)


#10. Count Zeros: Count how many zeros are present in a given number. Example: 1002030 → Output: 4
n=int(input("enter the number:"))
count=0
while n>0:
    digit=n%10
    if(digit == 0):
        count+=1
    n=n//10
print("total number of zeroes in n:",count)

16. Find the Smallest Digit: Find the smallest digit in a given number. 
n=int(input("enter the number:"))
largest = 9
while n>0:
    digit=n%10
    if(digit < largest):
        largest=digit
    n=n//10
print("the smallest digit will be:",largest)



#23. Second Largest Digit: Find the second-largest digit in a given number. Example: 58392 → Output: 8 
n=int(input("enter the number:"))
largest = -1
second_largest = -1
while n>0:
    digit=n%10

    if(digit>largest):
        second_largest=largest
        largest=digit
    elif digit > second_largest and digit != largest:
        second_largest=digit
        
    n=n//10
if second_largest == -1:
    print("there is no second largest")
else:
    print("the second largest number:",second_largest)    

#25. Digital Root: Keep adding the digits of a number until only a single digit remains.
#  Example: 9875 9 + 8 + 7 + 5 = 29 2 + 9 = 11 1 + 1 = 2 Output: 2 
number=int(input("enter the number:"))
while number >9:
    total=0
    while number>0:
        digit=number%10
        total+=digit
        number=number//10
    number=total
print(number)
"""

