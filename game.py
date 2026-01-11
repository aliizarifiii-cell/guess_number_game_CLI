import random

def generate_number(low=1, high=100):
    return random.randint(low, high)

def check_guess(secret, guess):
    if guess < secret:
        return "För lågt!"
    elif guess > secret:
        return "För högt!"
    else:
        return "Rätt!"
