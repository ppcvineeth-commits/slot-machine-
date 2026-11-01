import random

def spin_row():
    symbols = ['🥭', '🍎' ,'🍌','❤️','⭐']
    return [random.choice(symbols) for _ in range(3)]

def print_row(row):
    print(" | ".join(row))

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == "🥭":
            return bet * 3
        elif row[1] == "🍎":
            return bet * 4
        elif row[2] == "🍌":
            return bet * 5
        elif row[3] == "❤️":
            return bet * 6
        elif row[4] == "⭐":
            return bet * 7
    return 0
    
def main():
    balance = 100
    print("***********************")
    print("Welcome to Python Slots")
    print("Symbols: 🥭 🍎 🍌")
    print("***********************")
    
    while balance > 0:
        print(f"Current balance: {balance}")
        bet = int(input("Enter your bet: "))
        if bet <= 0:
            print("Invalid bet")
            continue
        if bet > balance:
            print("Insufficient balance")
            continue

        balance -= bet

        row = spin_row()
        print("Spinning....\n")
        print("*************")
        print_row(row)
        print("*************")

        payout = get_payout(row, bet)
        if payout > 0:
            print(f"You won ${payout} !!")
        else:
            print("Sorry you lost this round")

        balance += payout

        play_again = input("Do you want to spin again? (Y/N) : ").upper()
        if play_again != "Y":
            break
        
main()