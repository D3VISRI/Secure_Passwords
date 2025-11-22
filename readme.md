securepass/
│
├── login/
│   ├── login.py
│   └── users.json
│
├── manager/
│   ├── password_manager.py
│   └── saved_passwords.json
│
└── main.py


# Flow of Project

# Run main.py  
# → Ask user to Login or Signup  
# → If login success → show Main Dashboard  
# -------------------- #

# main.py contains
1. Import Login class from login/login.py  
2. Import PasswordManager class from manager/password_manager.py  
3. Run login.login()  
4. If login success → Show Main Dashboard  

# Main dashboard options


1. Profile Manager
2. Password Manager
3. Logout

# -------------------- #

# Inside Password Manager section:
1. Add new password
2. View passwords
3. Search password
4. Delete entry
5. Back to main





# -----------Overall flow----------------#

            Start program
            ↓
            main.py → Shows:
            1. Login
            2. Signup
            ↓
            User logs in
            ↓
            Dashboard:
            1. View Profile
            2. Change Password
            3. Password Manager
            4. Logout
            ↓
            If user chooses Password Manager:
                1. Add password
                2. View all saved passwords
                3. Back
            ↓
            User continues until logout
            ↓
            Exit
