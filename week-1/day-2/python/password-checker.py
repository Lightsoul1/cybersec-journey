password = input("Enter your password:")
length= len(password)
common = ["password", "123456", "qwerty", "abc123", "letmein", "monkey", "dragon", "111111", "baseball", "iloveyou"]

if password in common:
    print("Your password is too common. Please choose a different password.")
else:
    digits = 0
    for char in password:
        if char.isdigit():
            digits = digits +1
    uppercase = 0
    for char in password:
        if char.isupper():
            uppercase = uppercase +1

    Score = 0
    if length >= 12:
        Score = Score + 1
    if digits >= 1:
        Score = Score + 1
    if uppercase >= 1:
        Score = Score + 1

    if Score == 3:
        print("Your password is strong.")
    elif Score == 2:
        print("Your password is moderate.")
    else:
        print("Your password is weak. Please choose a stronger password.")

        
