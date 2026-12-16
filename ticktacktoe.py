import tkinter #tk-interface (graphical user interface library)
import tkinter as tk
from tkinter import *

#Tic Tac Toe Game [4x4 grid] - with time penalty
#game setup
playerX = "X"
playerO = "O"
curr_player = playerX

board = [[0, 0, 0, 0], 
         [0, 0, 0, 0], 
         [0, 0, 0, 0],
         [0, 0, 0, 0]]

#python color :)
color_blue = "#4584b6" #color of X
color_yellow = "#ffde57" #color of O
color_light_red = "#FF7F7F" #color of X/O if tie
color_light_green = "#90EE90" #color if won
color_gray = "#343434" #bg color
color_light_gray = "#646464" #bg color

count = 10
turns = 0
game_over = False
timer_id = None


# Set a countdown
def countdown():
  global count, timer_id, game_over

  if game_over:
    timer_id = None
    return

  countdown_label.config(text=f"Time: {count}")

  if count > 0:
    count -= 1
    timer_id = window.after(1000, countdown)
  else:
    countdown_label.config(text="Time's up!", foreground=color_light_red)
    game_over = True
    return

    
# Reset the timer (Rans out or After turn)
def reset_timer(seconds=10):
  global count, timer_id

  if timer_id is not None:
    window.after_cancel(timer_id)
    timer_id = None

  count = seconds
  countdown_label.config(text=f"Time: {count}", foreground="white")
  timer_id = window.after(1000, countdown)


# Place mark, Switch turns, and Check for a win or tie
def set_tile(row, column):
  global curr_player

  if game_over:
    return

  # It reset the timer after turn
  if not game_over:
    reset_timer()

  # If already taken spot X or O
  if board[row][column]["text"] != "":
    return 

  # It mark the board
  board[row][column]["text"] = curr_player 

  # X for blue, O for yellow
  if curr_player == playerX:
    board[row][column].config(foreground=color_blue)
  else:
    board[row][column].config(foreground=color_yellow)

  if curr_player == playerO: #switch player 
    curr_player = playerX
  else:
    curr_player = playerO

  turn_label["text"] = curr_player+"'s turn"

  # Check if winner
  check_winner()


# Winners angles (horizontal, vertical, diagonal)
def check_winner():
  global turns, game_over, timer_id
  turns += 1

  # Win horizontally, check 4 rows
  for row in range(4):
    if (board[row][0]["text"] == board[row][1]["text"] == board[row][2]["text"] == board[row][3]["text"] and board[row][0]["text"] != ""):
      turn_label.config(text=board[row][0]["text"]+" is the winner!", foreground=color_yellow)
      for column in range(4):
        board[row][column].config(foreground=color_light_green, background=color_light_gray)
      game_over = True
      return

  # Win vertically, checks 4 column
  for column in range(4):
    if(board[0][column]["text"] == board[1][column]["text"] == board[2][column]["text"] == board[3][column]["text"] and board[0][column]["text"] != ""):
      turn_label.config(text=board[0][column]["text"]+" is the winner!", foreground=color_yellow)
      for row in range(4):
        board[row][column].config(foreground=color_light_green, background=color_light_gray)
      game_over = True
      return

  # Win diagonally from (top left) to (bottom right)
  if (board[0][0]["text"] == board[1][1]["text"] == board[2][2]["text"] == board[3][3]["text"] and board[0][0]["text"] != ""):
    turn_label.config(text=board[0][0]["text"]+" is the winner!", foreground=color_yellow)
    for i in range(4):
      board[i][i].config(foreground=color_light_green, background=color_light_gray)
    game_over=True
    return

  # Win diagonally from (top right) to (bottom left)
  if (board[0][3]["text"] == board[1][2]["text"] == board[2][1]["text"] and board[3][0]["text"] != ""):
    turn_label.config(text=board[0][3]["text"]+" is the winner!", foreground=color_yellow)
    board[0][3].config(foreground=color_light_green, background=color_light_gray)
    board[1][2].config(foreground=color_light_green, background=color_light_gray)
    board[2][1].config(foreground=color_light_green, background=color_light_gray)
    board[3][0].config(foreground=color_light_green, background=color_light_gray)
    game_over=True
    return

  # When tied
  if (turns == 16):
    turn_label.config(text="Tie!", foreground=color_light_red)
    for row in range(4):
      for column in range(4):
        board[row][column].config(foreground=color_light_red, background=color_light_gray)
    game_over = True
    return

  
# Restart when clicked
def new_game():
  global turns, game_over, curr_player

  turns = 0
  game_over = False
  curr_player = playerX

  turn_label.config(text=curr_player+"'s turn", foreground="white")

  for row in range(4):
    for column in range(4):
      board[row][column].config(text="", foreground=color_blue, background=color_gray)

  reset_timer(10)


# Window setup
window = tkinter.Tk() #creat the game window
window.title("Tic Tac Toe")
window.resizable(False, False)

# Timer label above the (Player's turn)
countdown_label = tkinter.Label(window, 
                                text=f"Time: {count}",
                                font=("Consolas", 18),
                                background=color_gray,
                                foreground="white",)
countdown_label.pack(fill="x", pady=(10, 0))

# Player's turn 
frame = tkinter.Frame(window, background=color_gray)
turn_label = tkinter.Label(frame,
                           text=curr_player + "'s turn",
                           font=("Consolas", 20),
                           background=color_gray,
                           foreground="white")
turn_label.grid(row=0, column=0, columnspan=4, sticky="we", pady=(0, 10))

# Button for X & O 
for row in range(4):
  for column in range(4):
    board[row][column] = tkinter.Button(frame,
                                        text="",
                                        font=("Consolas", 50, "bold"),
                                        background=color_gray,
                                        foreground=color_blue,
                                        width=4,
                                        height=1,
                                        relief=SUNKEN,
                                        bd=5,
                                        command=lambda row=row,
                                        column=column: set_tile(row, column))
    board[row][column].grid(row=row+1, column=column) 


# Button for Restart
button = tkinter.Button(frame,
                        text="Restart",
                        font=("Consolas", 20),
                        background=color_gray,
                        foreground="white",
                        relief=FLAT,
                        command=new_game)
button.grid(row=5, column=0, columnspan=4, sticky="we")

# Makes bg color gray
window.config(background= color_gray) 

# Padding around the table
frame.pack(padx=10, pady=(0, 10)) 

# Center the window
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width / 2) - (window_width / 2))
window_y = int((screen_height / 2) - (window_height / 2))

icon = PhotoImage(file='TicTacToe.png')
window.iconphoto(True, icon)

# Format "(w)x(h)+(x)+(y)"
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

# Start countdown
timer_id = window.after(1000, countdown)

window.mainloop()


