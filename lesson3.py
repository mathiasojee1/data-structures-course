# recursion

def number(n):
    if n == 0:
        return

    number(n-1)
    print(n)

#n = int(input("Enter a number:"))
#number(n)


def reverse_number(n):
    if n == 0:
        return

    print(n)
    reverse_number(n-1)

#n = int(input("Enter a number:"))
#number(n)

def sum_of_numbers(n):
    if n == 0:
        return 0

    return n + sum_of_numbers(n-1)

#print(summ(4))

def countdown(n):
    if n == 0:
        print("blast off")
        return

    print(n)
    countdown(n-1)

#numm(6)

def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n-1)

#print(factorial(100))

def power(base, exponiant):
    if exponiant == 0:
        return 1 

    return base * power(base, exponiant-1)

#print(power(2, 3))

def reverse_string(text):
    if text == "":
        return ""

    return reverse_string(text[1:]) + text[0]

#print(reverse_string("racecar"))

def is_palindrome(text):
    if len(text) <= 1:
        return True

    if text[0] != text[-1]:
        return False

    return is_palindrome(text[1:-1])

#word = input("Enter a word:").lower()

#if is_palindrome(word):
    #print("palindrome")
#else:
    #print("Not a palindrome")

def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1

    return fibonacci(n-1) + fibonacci(n-2)

for i in range(100):
    print(fibonacci(i))

    
