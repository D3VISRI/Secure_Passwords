import os
import json
print('''#------------------------------#
         # Class of password manager    #
         #------------------------------#''')

class PasswordManager:
    def saveData(self):
        self.website = input("Enter your website")
        self.username = input("Enter your username")
        self.password = input("Enter your password")

        users_data={
            "name":self.username,
            "website": self.website,
            "password": self.password
        }



        if not os.path.exists("saved_passwords.json"):
            with open("saved_passwords.json", 'w') as f:
                json.dump([], f)
        
        with open("saved_passwords.json", "r") as f:
            users = json.load(f)

        users.append(users_data)

        with open("saved_passwords.json", "w") as f:
            json.dump(users, f, indent=4)

        print(" data saved to JSON file.")
# Add passwords  
    def addPasswords(self):

        #Enter website that u want to store password
        #Enter username
        # Enter password

        # Store them in pass.json

        self.saveData()


        


# view Passwords
    def viewPasswords(self):
        filepath = "saved_passwords.json"

        if not os.path.exists(filepath):
            print("No passwords saved yet")
            return
        with open(filepath, "r") as f:
            data = json.load(f)

        if not data:
            print("No passwords found")
            return
        
        print("#-----saved passwords------#")

        for d in data:
            print("Webiste: " +d['website'])
            print("name : "+ d['name'])
            print("password: "+ d['password'])
