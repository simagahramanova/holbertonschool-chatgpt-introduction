while True:
    try:
        row_input = input("Enter row (0, 1, or 2) for player " + player + ": ")
        col_input = input("Enter column (0, 1, or 2) for player " + player + ": ")

        if not row_input.strip() or not col_input.strip():
            print("Input cannot be empty!")
            continue

        row = int(row_input)
        col = int(col_input)

        if not (0 <= row < 3 and 0 <= col < 3):
            print("Invalid position! Enter numbers between 0 and 2.")
            continue

        if board[row][col] != " ":
            print("That spot is already taken! Try again.")
            continue

        break

    except ValueError:
        print("Invalid input! Please enter whole numbers only.")

board[row][col] = player
