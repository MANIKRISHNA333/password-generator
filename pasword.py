import random
import string

def get_password_length():
    while True:
        try:
            length = int(input("Enter password length (min 8): "))
            if length >= 8:
                return length
            else:
                print("Password must be at least 8 characters.")
        except ValueError:
            print("Please enter numbers only.")

def get_characters():
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    numbers = string.digits
    symbols = string.punctuation

    return lower + upper + numbers + symbols

def generate_password(chars, length):
    return "".join(random.sample(chars, length))

def main():
    print("=====================================")
    print("      PASSWORD GENERATOR TOOL        ")
    print("=====================================\n")

    length = get_password_length()
    chars = get_characters()
    password = generate_password(chars, length)

    print("\nGenerated Password:", password)
    print("=====================================")


if __name__ == "__main__":
    main()