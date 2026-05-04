import random
import time

def spin_symbols(symbols):
    return [random.choice(symbols) for _ in range(3)]

def main():
    symbols = ["CHERRY", "LEMON", "BELL", "BAR", "7"]

    three_pays = {"CHERRY": 5, "LEMON": 6, "BELL": 7, "BAR": 8, "7": 20}
    two_pays   = {"CHERRY": 2, "LEMON": 3, "BELL": 4, "BAR": 5, "7": 10}

    credits = 100
    min_bet, max_bet = 1, 5

    print("Welcome to the educational slot machine!")
    print("Starting credits:", credits)

    while credits > 0:
        print("\nCredits:", credits)

        while True:
            bet_input = input(f"Enter bet ({min_bet}-{min(max_bet, credits)}) or 'q': ").strip()
            if bet_input.lower() == 'q':
                return
            try:
                bet = int(bet_input)
                if bet < min_bet or bet > max_bet or bet > credits:
                    print("Invalid bet.")
                    continue
                break
            except ValueError:
                print("Invalid input.")

        credits -= bet

        # EFEITO DE GIRO
        print("Spinning", end="", flush=True)
        for _ in range(5):
            print(".", end="", flush=True)
            time.sleep(0.3)
        print()

        # Resultado
        result = spin_symbols(symbols)
        print(" | ".join(result))

        payout = 0
        if result[0] == result[1] == result[2]:
            payout = bet * three_pays[result[0]]
            print(f"Three of a kind: {result[0]}! You win {payout}.")
        elif result[0] == result[1] or result[0] == result[2] or result[1] == result[2]:
            if result[0] == result[1] or result[0] == result[2]:
                sym = result[0]
            else:
                sym = result[1]
            payout = bet * two_pays[sym]
            print(f"Two of a kind: {sym}! You win {payout}.")
        else:
            print("No win.")

        credits += payout

        if credits <= 0:
            print("Game over.")
            break

        if input("Spin again? (y/n): ").lower() != 'y':
            break

    print("Final credits:", credits)

if __name__ == "__main__":
    main()