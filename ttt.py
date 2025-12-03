
WIN_COMBINATIONS = [
  [0,1,2], # Top row
  [3,4,5],  # Middle row
  [6,7,8],  # bottom row
  [0,3,6], # Left column
  [1,4,7],  # Middle column
  [2,5,8],  # Right column
  [2,4,6], # right diagonal
  [0,4,8] # left diagonal
]
board = [' ' for _ in range(9)]

def clear_board():
    return [' ' for _ in range(9)]


def print_board():
    print("\n")
    print(" " + board[0] + " | " + board[1] + " | " + board[2] + " ")
    print()
    print(" " + board[3] + " | " + board[4] + " | " + board[5] + " ")
    print()
    print(" " + board[6] + " | " + board[7] + " | " + board[8] + " ")
    print("\n")


# board = [22, 222]
def is_full():
    # empty or partially empty
    return not (' ' in board) 


# board = [1,2,4,4]
# print(' ' not in board)

def check_winner(player):
    for condition in WIN_COMBINATIONS: 
        if board[condition[0]] == board[condition[1]] == board[condition[2]] == player:
            return True
    return False

def play():
    
    current_player = 'X'
    # game_over = False

    print('Welcome to Tic-Tac-Toe!')
    print("Positions are as follows:")
    print("0 | 1 | 2")
    print("3 | 4 | 5")
    print("6 | 7 | 8")
    print_board()

    # while not game_over:
    while True:

        move = input(f"Player {current_player}, enter your move (0-8): ")
        try:
            if move == 'exit':
                print(' Game Exited! Come again! :) ')
                break

            move = int(move) 
            if move < 0 or move > 8:
                print("Please select numbers 0 - 8. Try again!")
                continue
            if board[move] != ' ':
                print("This slot is already taken! Try again!")
                continue

            board[move] = current_player
            print_board()

            if check_winner(current_player):
                print(f'Player {current_player} is the WINNER!!')
                game_over = input(f'Do you want to keep playing? Type: y or n ')
                if game_over == 'n':
                    print('Game Exited! Come Again!')
                    break
                else:
                    current_player = 'X'


            if is_full(): 
                print('Draw!')
                game_over = input(f'Do you want to keep playing? Type: y or n ')
                if game_over == 'n':
                    print('Game Exited! Come Again!')
                    break
                else:
                    current_player = 'X'


            current_player = 'O' if current_player == 'X' else 'X'
        except:
            print("Error!!")

    

if __name__ == "__main__":
    play()
    current_player = 'X'
    check_winner(current_player)



