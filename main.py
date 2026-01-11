from game import generate_number, check_guess
from utils import get_user_guess
from messages import WELCOME, PLAY_AGAIN, ATTEMPTS

def choose_difficulty():
    while True:
        print("\nVälj svårighetsgrad:", flush=True)
        print("1. Lätt (1–20)", flush=True)
        print("2. Medium (1–50)", flush=True)
        print("3. Svår (1–100)", flush=True)
        choice = input("Ditt val: ")
        if choice == "1":
            return 1, 20
        elif choice == "2":
            return 1, 50
        elif choice == "3":
            return 1, 100
        else:
            print("Fel: Välj 1, 2 eller 3.", flush=True)

def main():
    print(WELCOME, flush=True)

    while True:
        low, high = choose_difficulty()
        secret = generate_number(low, high)
        attempts = 0
        guess = None

        print(f"\nJag har valt ett nummer mellan {low} och {high}. Börja gissa!\n", flush=True)

        while guess != secret:
            guess = get_user_guess()
            if guess is None:
                continue
            attempts += 1
            result = check_guess(secret, guess)
            print(result, flush=True)
        
        print(ATTEMPTS.format(attempts), flush=True)
        print("🎉 Grattis! 🎉\n", flush=True)

        again = input(PLAY_AGAIN).lower()
        if again != "j":
            print("Tack för att du spelade!", flush=True)
            break

if __name__ == "__main__":
    main()
