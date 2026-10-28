
import random
from colorama import init, Fore, Style

init(autoreset=True)

win_conditions = [
    (0,1,2), (3,4,5), (6,7,8),
    (0,3,6), (1,4,7), (2,5,8),
    (0,4,8), (2,4,6)
]

def display_board(board):
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))
        if i < 6:
            print("---+---+---")

def player_choice():
    symbol = input("Choose X or O: ").upper()
    while symbol not in ["X", "O"]:
        symbol = input("Choose X or O: ").upper()
    return symbol, "O" if symbol == "X" else "X"

def player_move(board, symbol):
    while True:
        try:
            pos = int(input("Choose position (1-9): ")) - 1
            if 0 <= pos < 9 and board[pos] not in ["X", "O"]:
                board[pos] = symbol
                break
            print("Invalid or occupied position!")
        except ValueError:
            print("Enter a number!")

def check_win(board, symbol):
    return any(all(board[i] == symbol for i in c)
               for c in win_conditions)

def check_full(board):
    return all(cell in ["X", "O"] for cell in board)

def ai_move(board, ai, player):
    for symbol in [ai, player]:
        for combo in win_conditions:
            if sum(board[i] == symbol for i in combo) == 2:
                for i in combo:
                    if board[i] not in ["X", "O"]:
                        board[i] = ai
                        return
    empty = [i for i in range(9) if board[i] not in ["X", "O"]]
    if empty:
        board[random.choice(empty)] = ai

def tic_tac_toe():
    name = input("Enter your name: ").strip() or "Player"

    while True:
        board = list("123456789")
        player, ai = player_choice()

        while True:
            display_board(board)
            player_move(board, player)

            if check_win(board, player):
                display_board(board)
                print(name, "wins!")
                break
            if check_full(board):
                print("It's a tie!")
                break

            ai_move(board, ai, player)
            if check_win(board, ai):
                display_board(board)
                print("AI wins!")
                break
            if check_full(board):
                display_board(board)
                print("It's a tie!")
                break

        if input("Play again? (yes/no): ").lower() != "yes":
            print("Thanks for playing!")
            break

tic_tac_toe()













