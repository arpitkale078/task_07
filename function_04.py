

username = input("Enter Username : ")
password = input("Enter Password : ")

def permission(username, password):
    user = "arpit078"
    pw = "pass078"

    print("-" * 30)

    
    if username == "" or password == "":
        print("Username or Password cannot be empty")
    elif user == username and pw == password:
        print("*** Successful login ***")
    elif user == username and pw != password:
        print("Wrong password")
    elif user != username and pw == password:
        print("Wrong username")
    else:
        print("Invalid credentials")

    print("-" * 30)

permission(username, password)

# Condition 1: Empty input check
# Condition 2: Correct username & password
# Condition 3: Correct username, wrong password
# Condition 4: Wrong username, correct password
# Condition 5: Both are wrong

    