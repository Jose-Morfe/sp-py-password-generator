
# Write your pseudocode 
import pyperclip
import random
#imports go up here

#characters to choose from for password
lettersandnumbers = "1234567890abcdefghijklmnopqrstuvwxyz"
random_password = (random.choice(lettersandnumbers))
#dictionary to save passwords

#program loop
for i in range(15):
    random_password += random.choice(lettersandnumbers)


#ask user for website
website = input("What Website or app is this password for?")

password = ""



print(f"Here's your password for {website}")

print(random_password)

print()
print()




#show password to dictionary
Password = {
    (website): (random_password)
}
#save password to clipboard
pyperclip.copy(random_password)

#reset password string

#print all passwords


print(Password)



# ask user if they want to enter another password
print("Do you want to print another password?")

yes_choices = ['yes', 'y']
no_choices = ['no', 'n']

while True:
    user_input = input("Do you want to continue? (y/n): ").lower()

    if user_input in yes_choices:
        website = input("What Website or app is this password for? ")

        password = ""

        print(f"Here's your password for {website}")
        print(random_password)

        print()
        print()

    elif user_input in no_choices:
        break

    else:
        print("Invalid input. Please enter yes/no.")



#print passwords one last time
print(Password)
print("Hello, World!")