'''
1 for snake
2 for water
3 for gun
'''

# 1st way

'''
import random
def gameWin(comp, you):
    # if two values are equal, declare a tie!
    if comp == you:
        return None

    # check for all possibilities when computer chose snake
    elif comp == 1:
        if you == 2:
            return False
        elif you == 3:
            return True

    # check for all possibilities when computer chose water
    elif comp == 2:
        if you == 1:
            return True
        elif you == 3:
            return False

    # check for all possibilities when computer chose gun
    elif comp == 3:
        if you == 1:
            return False
        elif you == 2:
            return True
        
print("Welcome to Snake, Water and Gun game!")
print("Computer's turn: Snake(1), Water(2), Gun(3)?")
randNo = random.randint(1, 3)
you = int(input("Your turn: Snake(1), Water(2), Gun(3)?\n"))
a = gameWin(randNo, you)
if a == None:
    print("The game is a tie!")
elif a:
    print("You win!")
else:
    print("You lose!")
print("Computer chose:", randNo)
print("You chose:", you)

'''

# 2nd way

computer = 3
you_dict = {1: "Snake", 2: "Water", 3: "Gun"}
you = int(input("Enter 1 for Snake, 2 for Water, 3 for Gun: "))
you_choice = you_dict[you]

if(computer == you):
    print(f"Both chose {you_choice}. It's a tie!")
elif(computer == 1 and you == 2):
    print("Computer chose Snake. You chose Water. You lose!")
elif(computer == 1 and you == 3):
    print("Computer chose Snake. You chose Gun. You win!")
elif(computer == 2 and you == 1):
    print("Computer chose Water. You chose Snake. You win!")
elif(computer == 2 and you == 3):
    print("Computer chose Water. You chose Gun. You lose!")
elif(computer == 3 and you == 1):
    print("Computer chose Gun. You chose Snake. You lose!")
elif(computer == 3 and you == 2):
    print("Computer chose Gun. You chose Water. You win!")
else:
    print("Invalid input! Please enter 1, 2, or 3.")

    


