import secrets
import string


def generate_password(length):
    """Generate a password using a cryptographically secure RNG.

    `secrets` (not `random`) is required for passwords: `random` is a
    Mersenne Twister PRNG whose output is predictable if the seed/state
    is known, so generated passwords could be reproduced by an attacker.
    """
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(characters) for _ in range(length))


if __name__ == '__main__':
    password_length = int(input('Password length: '))
    if password_length < 4:
        print("Password must be at least 4 characters")
    else:
        print("Generated password:", generate_password(password_length))
