


pin = int(input("Enter PIN : "))

def atm_access(pin):
    correct_pin = 2598
    print("-" * 30)

    if pin < 1000 or pin > 9999:
        print("Invalid PIN format (Must be 4 digits)")
    elif pin == correct_pin:
        print("Access Granted")   
    else:
        print("Wrong PIN")

    print("-" * 30)

atm_access(pin)

# Condition 1: Invalid length (ATM PIN is usually 4 digits)
# Condition 2: Correct PIN
# Condition 3: Wrong PIN
