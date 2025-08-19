# ATM Management System 

print("===== Welcome to ATM Management System =====")

pin = 1234
balance = 5000  
chances = 3

# Allow only 3 attempts
for attempt in range(chances):
    user_pin = int(input("Enter your 4-digit ATM PIN: "))
    if user_pin == pin:
        print("\nLogin Successful ")
        
        # Menu-driven ATM
        while True:
            print("\n-----ATM MENU -----")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")
            
            choice = int(input("Enter your choice (1-4): "))
            
            if choice == 1:
                print(f"\nYour Current Balance: ₹{balance}")
            
            elif choice == 2:
                deposit = float(input("Enter amount to deposit: ₹"))
                if deposit > 0:
                    balance += deposit
                    print(f"₹{deposit} deposited successfully ")
                    print(f"Updated Balance: ₹{balance}")
                else:
                    print("Invalid deposit amount ")
            
            elif choice == 3:
                withdraw = float(input("Enter amount to withdraw: ₹"))
                if withdraw <= balance and withdraw > 0:
                    balance -= withdraw
                    print(f"₹{withdraw} withdrawn successfully ")
                    print(f"Updated Balance: ₹{balance}")
                else:
                    print("Insufficient Balance or Invalid Amount ")
            
            elif choice == 4:
                print("Thank you for using ATM. Goodbye")
                break
            
            else:
                print("Invalid choice. Please try again ")
        
        break  
    
    else:
        print("Wrong PIN ")
        if attempt < chances - 1:
            print(f"You have {chances - attempt - 1} attempts left\n")
        else:
            print("Your card has been blocked. Contact bank ")
