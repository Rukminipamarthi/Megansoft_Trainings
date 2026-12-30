correct_pin = 1234
attempts = 0

while attempts < 3:

    pin = int(input("Enter your PIN: "))

    if pin == correct_pin:
        print("Login successful")
        break

    else:
        print("Incorrect PIN")
        attempts += 1

if attempts == 3:
    print("Your account is temporarily locked")