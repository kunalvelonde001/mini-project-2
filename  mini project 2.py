import tkinter as tk
from tkinter import messagebox

# Initialize variables
current_player = "O"
board = [""] * 9

# Function to handle button click
def button_click(index):
    global current_player

    if board[index] == "":
        board[index] = current_player
        buttons[index].config(text=current_player)

        if check_winner(current_player):
            messagebox.showinfo("Game Over", f"Player {current_player} wins!")
            reset_game()
        elif "" not in board:
            messagebox.showinfo("Game Over", "It's a Draw!")
            reset_game()
        else:
            current_player = "X" if current_player == "O" else "O"

# Function to check winner
def check_winner(player):
    win_conditions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
        (0, 4, 8), (2, 4, 6)               # diagonals
    ]
    for cond in win_conditions:
        if board[cond[0]] == board[cond[1]] == board[cond[2]] == player:
            return True
    return False

# Function to reset game
def reset_game():
    global current_player, board
    current_player = "O"
    board = [""] * 9
    for btn in buttons:
        btn.config(text="")

# GUI Setup
root = tk.Tk()
root.title("O and X Game (Tic Tac Toe)")
root.geometry("300x350")
root.resizable(False, False)

title_label = tk.Label(root, text="O and X Game", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

buttons = []
for i in range(9):
    btn = tk.Button(frame, text="", font=("Arial", 20), width=5, height=2,
                    command=lambda i=i: button_click(i))
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

reset_button = tk.Button(root, text="Restart Game", font=("Arial", 12), bg="lightblue", command=reset_game)
reset_button.pack(pady=10)

root.mainloop()