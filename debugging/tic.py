# A player wins by getting three matching symbols
# horizontally, vertically, or diagonally.
def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 5)


def check_winner(board):
    # Check rows
    for row in board:
        if row.count(row[0]) == len(row) and row[0] != " ":
            return True

    # Check columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != " ":
            return True

    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != " ":
        return True

    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != " ":
        return True

    return False


def tic_tac_toe():
    board = [[" "] * 3 for _ in range(3)]
    player = "X"

    # Maximum of nine valid moves
    for turn in range(9):

        print_board(board)

        # Validate user inputs
        while True:
            try:
                row_input = input(
                    "Enter row (0, 1, or 2) for player " + player + ": "
                )

                col_input = input(
                    "Enter column (0, 1, or 2) for player " + player + ": "
                )

                # Check for empty inputs
                if not row_input.strip() or not col_input.strip():
                    print("Input cannot be empty!")
                    continue

                # Check for whole numbers
                row = int(row_input)
                col = int(col_input)

                # Check valid range
                if not (0 <= row < 3 and 0 <= col < 3):
                    print("Invalid position! Enter numbers between 0 and 2.")
                    continue

                # Check whether position is occupied
                if board[row][col] != " ":
                    print("That spot is already taken! Try again.")
                    continue

                break

            except ValueError:
                print("Invalid input! Please enter whole numbers only.")

        # Place player's symbol
        board[row][col] = player

        # Check winner before switching players
        if check_winner(board):
            print_board(board)
            print("Player " + player + " wins!")
            return

        # Switch players
        if player == "X":
            player = "O"
        else:
            player = "X"

    # Check for a draw after nine valid moves
    print_board(board)
    print("It's a draw! Nobody wins.")


tic_tac_toe()
