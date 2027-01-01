import random
import string


def generate_password(length=14):
    characters = string.ascii_letters + string.digits + string.punctuation
    return "".join(random.choice(characters) for _ in range(length))


def main():
    length_input = input("Password length (press Enter for 14): ")
    length = int(length_input) if length_input else 14
    print(generate_password(length))


if __name__ == "__main__":
    main()
