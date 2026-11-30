# ==== MULTIPLE USER ATM/BANKING SYSTEM ====

account_info={
    4001:{"user_name":"xxx",
          "acc_pin":12345,
          "acc_balance":15000,
          "history":[]
          },
    4002:{"user_name":"yyy",
          "acc_pin":345789,
          "acc_balance":12000,
          "history":[]
          },
    4003:{"user_name":"zzz",
          "acc_pin":345678,
          "acc_balance":19400,
          "history":[]
          }
}
print("=== BANKING SYSTEM ===")
attempts=3
current_user_account=None
login=True
menu=True
while attempts>0:
    try:
        acc_no=int(input("Enter your account number :"))
    except ValueError:
        print("Invalid format of text !! Please enter numbers only")
        break
    if acc_no in account_info:
        acc_pin=int(input("Enter your account pin :"))
        if acc_pin == account_info[acc_no]["acc_pin"]:
            current_user_account=acc_no
            user_name=account_info[acc_no]["user_name"]
            print("Welcome",user_name,"to the ATM banking system")
            break
        else:
            attempts-=1
            print("Invalid account pin !! Attempts left :",attempts)
    else:
        attempts-=1
        print("Account number  does not found !! Attempts left :",attempts)
# if login:
#     user_data=account_info[current_user_account]
while menu:
    print("== ATM MENU ==")
    print("1.Check Balance")
    print("2.Withdraw")
    print("3.Deposit")
    print("4.Transaction Summary")
    print("5.Change Pin")
    print("6.Exit")
    choice=int(input("Enter your choice (1-6) :"))
    if choice==1:
            print("Your Account Balance :",account_info[acc_no]["acc_balance"])
            print()
    elif choice==2:
            withdraw_amount=int(input("Enter the amount to withdraw :"))
            if withdraw_amount<account_info[acc_no]["acc_balance"]:
                account_info[acc_no]["acc_balance"]-=withdraw_amount
                print("Account Balance after Withdrawal :",account_info[acc_no]["acc_balance"])
                account_info[acc_no]["history"].append("Amount Withdrawed")
            elif withdraw_amount>=account_info[acc_no]["acc_balance"]:
                print("Insufficient balance")
                account_info[acc_no]["history"].append("Insufficient Withdrawal balance")
            print()
    elif choice==3:
            deposit_amount=int(input("Enter the amount to deposit :"))
            account_info[acc_no]["acc_balance"]+=deposit_amount
            print("Account Balance after Deposit :",account_info[acc_no]["acc_balance"])
            account_info[acc_no]["history"].append("Amount Deposited")
            print()
    elif choice==4:
            if not account_info[acc_no]["history"]:
                print("No transaction made yet !!")
            else:
                print(account_info[acc_no]["history"])
            print()
    elif choice==5:
            current_pin=int(input("Enter the cuurent pin :"))
            if current_pin==account_info[acc_no]["acc_pin"]:
                new_pin=int(input("Enter the new account pin :"))
                account_info[acc_no]["acc_pin"]==new_pin
                print("Your new account pin was updated :)")
                account_info[acc_no]["history"].append("Account pin updated")
            print()
    elif choice==6:
            print("Thank you for visiting the ATM login system :)")
            menu=False
    else:
            print("Enter valid options from 1 to 6")
            print()    
        

        
        
