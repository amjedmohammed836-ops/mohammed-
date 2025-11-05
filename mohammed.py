import tkinter as tk
from tkinter import messagebox
import random

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("لعبة XO")
        self.current_player = "X"
        self.board = [" "] * 9
        self.buttons = []
        
        for i in range(3):
            for j in range(3):
                button = tk.Button(root, text="", font=('Arial', 30), width=5, height=2,
                                  command=lambda row=i, col=j: self.on_click(row, col))
                button.grid(row=i, column=j, padx=5, pady=5)
                self.buttons.append(button)
        
        reset_button = tk.Button(root, text="إعادة اللعب", font=('Arial', 14), command=self.reset_game)
        reset_button.grid(row=3, column=0, columnspan=3, pady=10)
    
    def on_click(self, row, col):
        index = row * 3 + col
        
        if self.board[index] == " ":
            self.board[index] = self.current_player
            self.buttons[index].config(text=self.current_player)
            
            if self.check_winner():
                messagebox.showinfo("نتيجة", f"الفائز هو {self.current_player}!")
                self.reset_game()
            elif " " not in self.board:
                messagebox.showinfo("نتيجة", "تعادل!")
                self.reset_game()
            else:
                self.switch_player()
                self.computer_move()
    
    def computer_move(self):
        empty_spots = [i for i, spot in enumerate(self.board) if spot == " "]
        if empty_spots:
            for spot in empty_spots:
                temp_board = self.board.copy()
                temp_board[spot] = "O"
                if self.check_winner(temp_board):
                    self.make_move(spot)
                    return
            
            for spot in empty_spots:
                temp_board = self.board.copy()
                temp_board[spot] = "X"
                if self.check_winner(temp_board):
                    self.make_move(spot)
                    return
            
            if self.board[4] == " ":
                self.make_move(4)
                return
            
            corners = [0, 2, 6, 8]
            available_corners = [c for c in corners if self.board[c] == " "]
            if available_corners:
                self.make_move(random.choice(available_corners))
                return
            
            self.make_move(random.choice(empty_spots))
    
    def make_move(self, index):
        self.board[index] = "O"
        self.buttons[index].config(text="O")
        
        if self.check_winner():
            messagebox.showinfo("نتيجة", "الكمبيوتر فاز!")
            self.reset_game()
        elif " " not in self.board:
            messagebox.showinfo("نتيجة", "تعادل!")
            self.reset_game()
        else:
            self.switch_player()
    
    def check_winner(self, board=None):
        if board is None:
            board = self.board
        
        for i in range(0, 9, 3):
            if board[i] == board[i+1] == board[i+2] != " ":
                return True
        
        for i in range(3):
            if board[i] == board[i+3] == board[i+6] != " ":
                return True
        
        if board[0] == board[4] == board[8] != " ":
            return True
        if board[2] == board[4] == board[6] != " ":
            return True
        
        return False
    
    def switch_player(self):
        self.current_player = "O" if self.current_player == "X" else "X"
    
    def reset_game(self):
        self.current_player = "X"
        self.board = [" "] * 9
        for button in self.buttons:
            button.config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()