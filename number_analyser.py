
def isEven(n):

    if n % 2 == 0:
      return True

    else:
        return False


def isPrime(n):

    if n <= 1:
        return False

    elif n == 2:
        return True

    elif n % 2 == 0:
        return False



    for i in range(3, n, 2):

       if n % i == 0:
           return False

       else:
           return True


def reverseInt(n):
    reverse = 0

    while n > 0:

        rightmost = n % 10

        reverse = (reverse * 10) + rightmost
        n = n // 10

    return reverse



def sumDigits(n):
    total = 0

    while n > 0:

        rightmost = n % 10

        total = total + rightmost
        n = n // 10

    return total

def main():
    number = int(input("Enter your number: "))

    print("even:", isEven(number))
    print("prime:", isPrime(number))
    print("reversed:", reverseInt(number))
    print("sum:", sumDigits(number))

if __name__ == "__main__":
     main()
