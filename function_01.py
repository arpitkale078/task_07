

pattern = input("Enter unlock pattern : ")

def unlock(p):
    correct_pattern = "078"

    print("-" * 30)
    
    if p == correct_pattern:
        print("Phone Unlocked")
    else:
        print("Wrong Pattern")

unlock(pattern)
