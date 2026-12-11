"""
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


#21. Without Multiplication: Multiply two positive integers using only addition and a while loop.
#Example: 5 × 4 = 20
a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
result = 0
while b>0:
    result += a
    b-=1
print(result)"""

#Without Division: Divide two positive integers using repeated subtraction. Display the quotient.
#Example: 17 ÷ 5 → Quotient = 3
a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
result = 0
while a >= b:
    a-=b
    result+=1
print("the quotient :",result)

