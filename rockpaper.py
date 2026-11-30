import random 
print("==== ROCK PAPER SCISSORS GAME ====")
print("Rules:")
print("1. Rock beats scissors")
print("2. scissors beats paper")
print("3. paper beats rock")
print("4. same choice= Draw")
isRunning=True
while isrunning:
   choice = int(input("Enter your choice:"))
if choice == 4:
   isRunning = False
   print("Thank u for playing!")
   break

if choice == 1:
   user_choice = "Rock"

elif choice == 2:
   user_choice = "Paper"

elif choice == 3:
   user_choice = "Scissor"
else:
   print("Invalid choice! Try again.")
   continue
computer_choice =random.choice(["Rock", "Paper", "Scissors"])
 