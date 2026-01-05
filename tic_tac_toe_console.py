import os


def clear_screen():
    """Clear the console screen in a cross-platform way."""
    os.system("cls" if os.name == "nt" else "clear")


def create_board():
    """Return a new empty 3x3 Tic Tac Toe board."""
    return [[" " for _ in range(3)] for _ in range(3)]


def print_board(board):
    """Display the current state of the board."""
    print("\n   1   2   3")
    for i, row in enumerate(board, start=1):
        print(f"{i}  " + " | ".join(row))
        if i < 3:
            print("  " + "-" * 11)
    print()


def is_valid_move(board, row, col):
    """Check if a move is valid (inside board and on an empty cell)."""
    if not (0 <= row < 3 and 0 <= col < 3):
        return False
    return board[row][col] == " "


def check_winner(board, player):
    """Return True if the given player has won."""
    # Rows
    for row in board:
        if all(cell == player for cell in row):
            return True

    # Columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True

    # Diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True

    return False


def is_draw(board):
    """Return True if the board is full and there is no winner."""
    return all(cell != " " for row in board for cell in row)


def get_player_move(player):
    """
    Ask the current player for a move and validate input format.
    Returns (row_index, col_index).
    """
    while True:
        move = input(f"Player {player}, enter your move as row,col (e.g., 1,3): ").strip()

        # Basic format check
        if "," not in move:
            print("Invalid format. Please use row,col (e.g., 2,3).")
            continue

        row_str, col_str = (part.strip() for part in move.split(",", 1))

        if not (row_str.isdigit() and col_str.isdigit()):
            print("Row and column must be numbers between 1 and 3.")
            continue

        row = int(row_str) - 1
        col = int(col_str) - 1

        if not (0 <= row < 3 and 0 <= col < 3):
            print("Row and column must be between 1 and 3.")
            continue

        return row, col


def play_single_game():
    """Play one full game of Tic Tac Toe."""
    board = create_board()
    current_player = "X"

    while True:
        clear_screen()
        print("Tic Tac Toe - 2 Player (X and O)")
        print_board(board)

        # Get and validate move
        row, col = get_player_move(current_player)
        if not is_valid_move(board, row, col):
            print("That cell is already taken or invalid. Try again.")
            input("Press Enter to continue...")
            continue

        # Make the move
        board[row][col] = current_player

        # Check for winner
        if check_winner(board, current_player):
            clear_screen()
            print_board(board)
            print(f"Player {current_player} wins! 🎉")
            break

        # Check for draw
        if is_draw(board):
            clear_screen()
            print_board(board)
            print("It's a draw!")
            break

        # Switch player
        current_player = "O" if current_player == "X" else "X"


def ask_replay():
    """Ask the user if they want to play again. Return True/False."""
    while True:
        choice = input("Do you want to play again? (y/n): ").strip().lower()
        if choice in ("y", "yes"):
            return True
        if choice in ("n", "no"):
            return False
        print("Please enter 'y' or 'n'.")


def main():
    """Main loop handling replay."""
    while True:
        play_single_game()
        if not ask_replay():
            print("Thanks for playing Tic Tac Toe!")
            break


if __name__ == "__main__":
    main()



