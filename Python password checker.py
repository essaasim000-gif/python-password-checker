#Username and password checker 

#RULES FOR THE USERNAME: 
#Must not be longer than 12 characters
#Must not contain any special characters 
#Must not contain spaces 

#RULES FOR PASSWORDS: 
#Must contain digits 
#Must have a combination of capital and small letters

#Taking inputs 

Tempusername = input("Please enter your username: ")
Temppassword = input("Please enter your password: ")
Check1 = False
Check2 = False
#Checking the username against the set criteria for any anomalies
if len(Tempusername) > 12:
    print("Your username cannot be longer than 12 characters")
elif any(char.isspace() for char in Tempusername):
    print("There cannot be any spaces in your username")
elif any(char.isalnum() for char in Tempusername) == -1:
    print("There can't be any special characters in your username")
else:
    username = Tempusername
    print("The entered username does not contain any anomalies")
    Check1 = True

#Checking the entered password against the set criteria for any anomalies

has_upper = any(char.isupper() for char in Temppassword)
has_lower = any(char.islower() for char in Temppassword)

if any(char.isalnum() for char in Temppassword) == -1:
    print("The entered password must contain some digits")
elif has_upper and has_lower: 
    print("The entered password is correct")
    password = Temppassword
    Check2 = True

if Check1 == False or Check2 == False:
    print("Please try again")
else:
    print(f"welcome {username}")
 
