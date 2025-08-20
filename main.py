def print_board(board): #display board status
    for row in board:
        print(row)

def board_generate(num): #you can choose the dimension of the board
    board = []
    for i in range(num):
        row = ["_"] * num
        board.append(row)
    return board

def is_empty(board, row, col):
    if board[row][col] == "_":
        return True
    return False

def check_input(inputs, statement):
    while True:
        try:
            if 0 <= inputs <= 2:
                return inputs
            else:
                print("Invalid input, try again.")
                inputs = int(input(statement))
        except ValueError:
            print("Please enter a valid integer.")
            inputs = int(input(statement))

def is_winner(board):
    size = len(board)
    if all("_" not in row for row in board):
        print("It's a draw!")
        return 2
    # Check rows
    for row in board:
        if row.count("X") == size:
            print("Player 1 wins! 1")
            return True
        if row.count("O") == size:
            print("Player 2 wins! 2")
            return True

    # Check columns
    for col in range(size):
        if all(board[row][col] == "X" for row in range(size)):
            print("Player 1 wins! 3")
            return True
        if all(board[row][col] == "O" for row in range(size)):
            print("Player 2 wins! 4")
            return True

    # Check diagonals
    if all(board[i][i] == "X" for i in range(size)) or all(board[i][size-1-i] == "X" for i in range(size)):
        print("Player 1 wins! 5")
        return True
    if all(board[i][i] == "O" for i in range(size)) or all(board[i][size-1-i] == "O" for i in range(size)):
        print("Player 2 wins! 6")
        return True

    return False

def get_int_input(statement):
    while True:
        try:
            value = int(input(statement))
            return value
        except ValueError:
            print("Please enter a valid integer.")

def main():
    i = 1
    while i > 0:
        if i == 1: #start game
            size = get_int_input("Please enter the board size: ")
            board = board_generate(size)
            print_board(board)
            i += 1
        elif i == 2:
            print("Player 1's turn")
            row = check_input(get_int_input("Enter row : "), "Enter row : ")
            col = check_input(get_int_input("Enter col : "), "Enter col : ")
            if is_empty(board, row, col):
                board[row][col] = "X"
                i = 3
                print_board(board)
            else:
                print("Choose another position")
                i = 2

            if is_winner(board):
                i = 4 #start another game
            elif is_winner(board) == 2:
                print("It is a tie")
                i = 4

        elif i == 3:
            print("Player 2's turn")
            row = check_input(get_int_input("Enter row : "), "Enter row : ")
            col = check_input(get_int_input("Enter col : "), "Enter col : ")
            if is_empty(board, row, col):
                board[row][col] = "O"
                i = 2
                print_board(board)
            else:
                print("Choose another position")
                i = 3
            if is_winner(board):
                i = 4 #start another game
        elif i == 4:
            print("Game over!")
            play_again = input("Do you want to play again? (yes/no): ")
            if play_again.lower() == "yes":
                main()
            else:
                print("Thanks for playing!")
                exit()

main()