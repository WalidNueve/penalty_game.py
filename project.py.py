
print("Welcome to the band name generator")
name = input("In wich city were you born\n")
pet = input("What is the name of your pet\n")
print("Your band name is: " + name  + " " + pet)




print("Welcome to the tip calculator")
bill = float(input("What was the total bill €"))
# float omdat het een getal is en waarschnlijk 2 getallen achter de komma 
tip = int(input("What preventage tip would you like to give? 10 12 15"))
# int omdat het en getal is zelfde voor people 
people = int(input ("How many people to split the bill?"))
tip_as_precent = tip / 100
total_tip_ammount = bill * tip_as_precent
total_bill = bill + total_tip_ammount
bill_per_person = total_bill / people
final_amount = round(bill_per_person, 2)
print(f"Each person should pay €{final_amount }")

# first project 
print(r"""

           _...----.._
        ,:':::::.     `>.
      ,' |:::::;'     |:::.
     /    `'::'       :::::\
    /         _____     `::;\
   :         /:::::\      `  :
   | ,.     /::SSt::\        |
   |;:::.   `::::::;'        |
   ::::::     `::;'      ,.  ;
    \:::'              ,::::/
     \                 \:::/
      `.     ,:.        :;'
        `-.::::::..  _.''
           ```----'''

""")
import random
print("Welcome to the penalty game!")
print("The goal is to score a penalty")

choice1 = input('Which foot do you kick with? type "right" or "left"?').lower()

if choice1 == "left":
    # je bent door 
    shot1 = input('where are you shooting type "right" or "left" or "middle').lower()

    keeper = random.choice(["left", "right", "middle"])
    print(f"The keeper dives to the {keeper}!")



    if shot1 == keeper:
        print("Saved!! Game over!! Loser LLL")

    else:
        print("GOAAAAALLLLLLLLLLL!!!! You win")

    

elif choice1 == "right":
    print('You have an injury on your right leg and cannot take the penalty kick Game Over!')