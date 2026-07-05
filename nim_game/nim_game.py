def main():
    print("Welcome to the Game of NIM!\n")
    print("Choose an option:")
    print("1 - Single match")
    print("2 - Championship\n")

    choice = int(input())

    if choice == 1:
        print("You selected a single match.\n")
        play_match()
    elif choice == 2:
        print("You selected a championship!\n")
        play_championship()
    else:
        print("\nInvalid option. Try again.")
        main()


def play_match():
    n = int(input("Number of pieces? "))
    m = int(input("Maximum pieces per move? "))

    if n < 1 or m < 1:
        print("Invalid values. Try again.\n")
        return play_match()

    user_score = 0
    comp_score = 0

    if n % (m + 1) != 0:
        print("\nComputer starts!\n")
        turn = "computer"
    else:
        print("\nYou start!\n")
        turn = "user"

    while n > 0:

        if turn == "user":
            move = user_move(n, m)
            n -= move
            print(f"You removed {move} piece(s).")

            if n == 0:
                print("\nGame over! You win!\n")
                return "user"

            turn = "computer"

        else:
            move = computer_move(n, m)
            n -= move
            print(f"Computer removed {move} piece(s).")

            if n == 0:
                print("\nGame over! Computer wins!\n")
                return "computer"

            turn = "user"

        if n == 1:
            print("1 piece remaining.\n")
        else:
            print(f"{n} pieces remaining.\n")


def computer_move(n, m):
    if n <= m:
        return n
    elif n <= 2 * m:
        return n - m - 1
    elif n == 2 * m:
        return m - 1
    else:
        return m


def user_move(n, m):
    move = int(input("How many pieces will you remove? "))

    while move < 1 or move > m or move > n:
        print("Invalid move. Try again.\n")
        move = int(input("How many pieces will you remove? "))

    return move


def play_championship():
    user_wins = 0
    comp_wins = 0

    for i in range(1, 4):
        print(f"\n**** Round {i} ****\n")
        winner = play_match()

        if winner == "user":
            user_wins += 1
        else:
            comp_wins += 1

    print("\n**** Championship finished! ****\n")
    print(f"Score: You {user_wins} X {comp_wins} Computer")

main()