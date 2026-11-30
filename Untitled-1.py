'''=int(input('Enter your age:'))
criteria_age=20
if(age>=criteria_age):
    print('Eligible for voting')
else:
    print('Not eligible')'''

'''min_bal=2000
balance=8000
withdraw_amt = int(input('Enter amount to be withdrawn: '))
if withdraw_amt>balance:
    print('Insufficient balance..!!')
elif balance-withdraw_amt<min_bal:
    print('Minimum balance limit should be satisfied')
else:
    balance=balance-withdraw_amt
    print('Withdraw successfull')
    print('Remaining balance',balance)'''

'''a = 10
b = 20
print('1.Addition')
print('2.Subtraction')
print('3.Division')
print('4.Multiplication')

choice=int(input('Enter your choice'))
if choice==1:
    print('addition,a+b')
elif choice==2:
    print('subtraction,a-b')
elif choice==3:
    print('division,a/b')
elif choice==4:
    print('multiplication,a*b')
else:
    print('Invalid choice')'''



'''balance = 10000
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Balance Check")
  

    choice = int(input("Enter your choice: "))

    if choice == 1:
        deposite = int(input('Enter amount to deposite: '))
        Balance = Balance + deposite
        print("Amount deposited successfully!")
        print('Available balance:', Balance)
     elif choice==2:
           withdraw= int(input('Enter amount to withdraw:'))
           if withdraw <= Balance - withdraw
           print('withdrawal successfull!')
           print('Available Balance:', Balance)
      else:
           print('Insufficient balance!')
     elif choice==3:
          print('your current balance is:',Balance)
      elif choice==4:
           isRunning=False
    else
        print('Invalid choice!')'''

Balance = 10000
isRunning = True

while isRunning:

    print("\n===== BANK APPLICATION =====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Balance Check")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        deposite = int(input("Enter amount to deposit: "))

        if deposite > 0:
            Balance = Balance + deposite
            print("Amount deposited successfully!")
            print("Available balance:", Balance)
        else:
            print("Invalid amount!")

    elif choice == 2:
        withdraw = int(input("Enter amount to withdraw: "))

        if withdraw > 0 and withdraw <= Balance:
            Balance = Balance - withdraw
            print("Withdrawal successful!")
            print("Available Balance:", Balance)
        else:
            print("Insufficient balance or invalid amount!")

    elif choice == 3:
        print("Your current balance is:", Balance)

    elif choice == 4:
        isRunning = False
        print("Thank you for using our bank!")

    else:
        print("Invalid choice!")

     
           
   