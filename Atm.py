username=["aman jhangra" , "aadi" ,"nayra saini"]
passwords=["Aman123", "aaditya23","NayraS124"]


InputUsername=input("Enter Your username....").lower()

if InputUsername.lower() in username:
    Inputpassword=input("Enter Your password....")
    if Inputpassword in passwords and  username.index(InputUsername)==passwords.index(Inputpassword):
        print("Authentication was Successfull Welcome..")
        Balance=5000
        while True:
            Choice=int(input("1.Deposit Money.. \n2.Withdraw Money.. \n3.Balance.. \n4.Exit.. \n Enter your Choice..\n\n\n "))
            if Choice==1:
                amt=int(input("Enter Amt"))
                Balance+=amt
                print(f"{amt} Money Deposited")
            elif Choice==2:
                amt=int(input("Enter Amt"))
                Balance-=amt
                print(f"{amt}  Withdrawn")
            elif Choice==3:
                print(f"Your Balance is {Balance}")
            elif Choice==4:
                break
            else:
                print("Invalid Choice")

    else:
        print("Wrong Password..")

else:
    print("Invalid Username...")
