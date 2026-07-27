                           # SNAKE WATER GUN #
                           
import random
comp = ["Snake","Water","Gun"]                
computer = random.choice(comp)         
player = input("Enter your choice Snake, Gun or Water : ").capitalize()
print(f"Computer's Choice is: {computer}")

if player == computer :
    print("Its Draw")
elif player == "Snake" and computer == "Water":
    print("You won 🥳 !!")
    
elif player == "Snake" and computer == "Gun":
    print("You lost buddy ☹️ !!")

elif player == "Water" and computer=="Snake":
    print("You lost buddy ☹️ !!")
elif player == computer:
    print("Its Draw")
    
elif player == "Water" and computer == "Gun":
    print("You won 🥳 !!")


elif player == "Gun" and computer=="Snake":
    print("You won 🥳 !!")
elif player == "Gun" and computer == "Water":
    print("You lost buddy ☹️ !!")
    
elif player ==  computer:
    print("Its Draw")
    
else:
    print("Enter valid options available.")



    
