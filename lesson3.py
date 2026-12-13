# recursion

def number(n):
    if n == 0:
        return

    number(n-1)
    print(n)

#n = int(input("Enter a number:"))
#number(n)


def number(n):
    if n == 0:
        return

    print(n)
    number(n-1)

#n = int(input("Enter a number:"))
#number(n)

def summ(n):
    if n == 0:
        return 0

    return n + summ(n-1)

#print(summ(4))

def numm(n):
    if n == 0:
        print("blast off")
        return

    print(n)
    numm(n-1)

#numm(6)