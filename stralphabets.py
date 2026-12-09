text = input("Enter a string:")
if text.isalpha():
    print("Only Alphabets")
elif text.isdigit():
    print("Only Digits")
else:
    print("contains special characters")
