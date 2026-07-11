#This is the introduction to the story time program. It will ask for your name and welcome you to the story.
n= input("Enter your name: ")
print("welcome, " + n + "!")
#This ask the user for their age and then welcomes them to the story.
n2= input("What is your age? ")
print("Great! You are " + n2 + " years old. Let's start the story!")
n3= input("What is your favorite color? ")
print("Awesome! " + n3 + " is a great color. Let's continue the story!")
#This ask the user for their favorite animal and then welcomes them to the story.
n4= input("What is your favorite animal? ")
print("Cool! " + n4 + " is a wonderful animal. Let's keep going!")
n5= input("write your pirate name: ")
print("Ahoy, " + n5 + "! Welcome to the high seas!")
n6= input("how many gold coins were found? ")
print("Wow! " + n6 + " gold coins! That's a lot of treasure!")
#this ask the user for how many pirates are in their crew and then welcomes them to the story.
n7= input("How many pirate are in your crew? ")
share = int(n6) / int(n7)
print("That's a mighty crew, " + n5 + "!")
print("Each pirate gets " + str(share) + " gold coins!")
if int(n7) >= 15:
    print("That's a big crew! You must be a great leader, " + n5 + "!")
secret = 7
n8= input("guess the secret number between 1 and 10: ")
if int(n8) == secret:
    print("Congratulations! You guessed the secret number!")
else:
    print("Sorry, that's not the secret number.")
Ask=input("what is the magic word? ")
for i in range(5):
    print(Ask)
inventory=['Sword', 'Compass', 'Map', 'Key', 'Lantern']   
print("Your inventory includes: ")
for items in inventory:
    print(items)
Total_items = len(inventory)
print("You have a total of " + str(Total_items) + " items in your inventory.")
age= int(n2)
if age >= 18:
    print("You are old enough to be a pirate!")
else:
    print("You are too young to be a pirate, but you can still enjoy the story!")
Gold= input("How many gold coins do you want to add to your inventory? ")
Sliver= input("How many silver coins do you want to add to your inventory? ")
Total= int(Gold) + int(Sliver)
differnce= int(Gold) - int(Sliver)
product= int(Gold) * int(Sliver)
divison= int(Gold) / int(Sliver)
print("The total number of coins you have is: " + str(Total))
print("The difference between gold and silver coins is: " + str(differnce))
print("The product of gold and silver coins is: " + str(product))
print("The division of gold and silver coins is: " + str(divison))
secret= 12
attempts= 3
while attempts > 0:
    Guess= input("Guess the secret number between 1 and 20: ")
    if int(Guess) == secret:
        print("Congratulations! You guessed the secret number!")
        break
    else:
        attempts -= 1
        print("Sorry, that's not the secret number. You have " + str(attempts) + " attempts left.")