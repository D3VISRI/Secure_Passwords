from Auth.auth import Auth
from manager import PasswordManager

def main():
    auth = Auth()

    user = auth.login()

    print("Welcome {user}")

    pm = PasswordManager()


    while True:

        print("1. Add Passwords")
        print("2. view Passwords")
        print("3. Exit")


        choice = int(input("Enter your choice"))
        if choice ==1:
            pm.addPasswords(user)

        elif choice ==2:
            pm.viewPasswords(user)

        elif choice ==3:
            exit()
        else:
            print("Invalid choice")


if __name__ == main():
    
    main()