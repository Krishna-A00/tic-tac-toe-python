"""Tic Tac Toe - a simple two-player console game written in Python."""

WINNING_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),             # diagonals
]


def show_board(board):
    """Print the board in a 3x3 grid."""
    print()
    for row in range(3):
        a, b, c = board[row * 3: row * 3 + 3]
        print(f" {a} | {b} | {c} ")
        if row < 2:
            print("---+---+---")
    print()


def get_winner(board):
    """Return 'X' or 'O' if someone has won, otherwise None."""
    for a, b, c in WINNING_LINES:
        if board[a] == board[b] == board[c] and board[a] in ("X", "O"):
            return board[a]
    return None


def is_draw(board):
    """The game is a draw when every square is filled and nobody has won."""
    return all(square in ("X", "O") for square in board)


def ask_move(board, player):
    """Keep asking until the player enters a valid, free square (1-9)."""
    while True:
        choice = input(f"Player {player}, choose a square (1-9): ").strip()
        if not choice.isdigit() or not 1 <= int(choice) <= 9:
            print("Please enter a number from 1 to 9.")
            continue
        index = int(choice) - 1
        if board[index] in ("X", "O"):
            print("That square is already taken. Try another one.")
            continue
        return index


def play_game():
    """Play one full game."""
    board = [str(n) for n in range(1, 10)]
    player = "X"

    while True:
        show_board(board)
        board[ask_move(board, player)] = player

        if get_winner(board):
            show_board(board)
            print(f"Congratulations! Player {player} wins!")
            return
        if is_draw(board):
            show_board(board)
            print("It's a draw!")
            return

        player = "O" if player == "X" else "X"


def main():
    print("Welcome to Tic Tac Toe!")
    print("Squares are numbered 1-9, left to right, top to bottom.")
    while True:
        play_game()
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
