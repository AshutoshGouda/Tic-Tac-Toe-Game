import tkinter as tk
from tkinter import messagebox


class TicTacToeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")

        self.current_player = "X"
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.buttons = [[None for _ in range(3)] for _ in range(3)]

        self.status_label = tk.Label(
            self.root,
            text=f"Player {self.current_player}'s turn",
            font=("Arial", 14),
        )
        self.status_label.grid(row=0, column=0, columnspan=3, pady=(10, 5))

        self.create_board_buttons()

        reset_button = tk.Button(
            self.root,
            text="Reset",
            font=("Arial", 12),
            command=self.reset_game,
        )
        reset_button.grid(row=4, column=0, columnspan=3, pady=(5, 10))

    def create_board_buttons(self):
        for r in range(3):
            for c in range(3):
                btn = tk.Button(
                    self.root,
                    text="",
                    width=5,
                    height=2,
                    font=("Arial", 20),
                    command=lambda row=r, col=c: self.on_button_click(row, col),
                )
                btn.grid(row=r + 1, column=col_to_grid(c), padx=5, pady=5)
                self.buttons[r][c] = btn

    def on_button_click(self, row, col):
        if self.board[row][col] or self.is_game_over():
            return

        self.board[row][col] = self.current_player
        self.buttons[row][col].config(text=self.current_player, state="disabled")

        if self.check_winner(self.current_player):
            self.status_label.config(text=f"Player {self.current_player} wins!")
            self.disable_all_buttons()
            return

        if self.is_draw():
            self.status_label.config(text="It's a draw!")
            return

        self.current_player = "O" if self.current_player == "X" else "X"
        self.status_label.config(text=f"Player {self.current_player}'s turn")

    def check_winner(self, player):
        # Rows and columns
        for i in range(3):
            if all(self.board[i][j] == player for j in range(3)):
                return True
            if all(self.board[j][i] == player for j in range(3)):
                return True

        # Diagonals
        if all(self.board[i][i] == player for i in range(3)):
            return True
        if all(self.board[i][2 - i] == player for i in range(3)):
            return True

        return False

    def is_draw(self):
        return all(self.board[r][c] for r in range(3) for c in range(3))

    def is_game_over(self):
        return self.check_winner("X") or self.check_winner("O") or self.is_draw()

    def disable_all_buttons(self):
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(state="disabled")

    def reset_game(self):
        self.current_player = "X"
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.status_label.config(text=f"Player {self.current_player}'s turn")
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(text="", state="normal")


def col_to_grid(c):
    # Helper to keep grid placement clear and easily adjustable if needed.
    return c


def main():
    root = tk.Tk()
    TicTacToeGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()


