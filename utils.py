def get_user_guess():
    try:
        guess = int(input("Gissa ett nummer: "))
        return guess
    except ValueError:
        print("Fel: Du måste skriva ett heltal!")
        return None
