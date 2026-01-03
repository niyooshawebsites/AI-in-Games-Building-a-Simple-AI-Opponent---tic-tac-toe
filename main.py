import numpy as np
from sklearn.tree import DecisionTreeClassifier
import random

# Map board positions: 1 = player(X), -1 = AI(O), 0 = empty

# Generate simple training data for AI
# X = board states, y = best move index (0-8)
# For simplicity, we create basic scenarios
X_train = []
y_train = []

# Helper to add training examples
def add_training_example(board, move):
    X_train.append(board.copy())
    y_train.append(move)

# Example: empty board -> take center
add_training_example([0,0,0,0,0,0,0,0,0], 4)
# Example: opponent is in corner, take opposite
add_training_example([1,0,0,0,-1,0,0,0,0], 8)
# Example: AI can win
add_training_example([-1,-1,0,1,1,0,0,0,0], 2)
add_training_example([0,-1,-1,1,1,0,0,0,0], 0)

# You can add more training data manually or generate programmatically

# Train the AI model
model = DecisionTreeClassifier()
model.fit(X_train, y_train)

# Initialize board
board = [0]*9

def print_board():
    symbols = {1:"X", -1:"O", 0:" "}
    print()
    for i in range(3):
        print(f" {symbols[board[i*3]]} | {symbols[board[i*3+1]]} | {symbols[board[i*3+2]]} ")
        if i < 2:
            print("---|---|---")
    print()

def check_winner(player):
    wins = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # columns
        [0,4,8], [2,4,6]            # diagonals
    ]
    for combo in wins:
        if all(board[i]==player for i in combo):
            return True
    return False

def check_draw():
    return 0 not in board

# Player move
def player_move():
    while True:
        move = input("Enter your move (1-9): ")
        if move.isdigit():
            move = int(move)-1
            if 0 <= move <=8 and board[move]==0:
                board[move] = 1
                break
        print("Invalid move! Try again.")

# AI move using ML model
def ai_move():
    board_input = np.array(board).reshape(1,-1)
    move = model.predict(board_input)[0]
    # If predicted move is taken, pick random empty
    if board[move] != 0:
        empty = [i for i,v in enumerate(board) if v==0]
        move = random.choice(empty)
    board[move] = -1

# Main game loop
def play_game():
    print("Tic-Tac-Toe: You (X) vs AI (O)")
    print_board()
    
    while True:
        player_move()
        print_board()
        if check_winner(1):
            print("You win! 🎉")
            break
        if check_draw():
            print("It's a draw! 🤝")
            break
        
        print("AI is making a move...")
        ai_move()
        print_board()
        if check_winner(-1):
            print("AI wins! 🤖")
            break
        if check_draw():
            print("It's a draw! 🤝")
            break

play_game()
