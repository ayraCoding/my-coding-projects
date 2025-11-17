import random
selNumber = random.randint(1,1000)
number = int(input("pick a number: "))
while True:
    if number < 1 or number > 1000:
        print("try again between 1 and 1000")
    if number > 1 and number < 1000:
        if selNumber == number:
            print("congrats! you won")
            break
        elif selNumber > number:
            print("try a bigger number")
            number = int(input("pick a number: "))
        elif selNumber < number:
            print("try a smaller number")
            number = int(input("pick a number:  "))





