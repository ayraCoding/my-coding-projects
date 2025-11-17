import random
password = int(input("enter your password length: "))
passarray = [1,2,3,4,5,6,7,8,9,"a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w"
,"x","y","z","A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z","!","@","#","$","%"]
result = []
num = 0
for i in range(0,password):
    index = random.randint(num,65)
    result.append(passarray[index])
    num += 10
    if num > 60:
        num = 0
print("your random password is: ", result)


