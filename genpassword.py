import random
import string


def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation


    password = ''.join(random.choice(characters) for _ in range(length))
    return password


if __name__ == '__main__':
    password_length = int(input('Password length: '))

    if password_length <4:
        print("Password must be at least 4 character")
    else:
        generate_password= generate_password(password_length)
        print("generated Password : ", generate_password)