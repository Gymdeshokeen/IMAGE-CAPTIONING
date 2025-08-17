import math

HUMAN = 'X'
AI = 'O'

board = [' ' for _ in range(9)]

def print_board(board):
    print()
    for row in [board[i*3:(i+1)*3] for i in range(3)]:
        print('| ' + ' | '.join(row) + ' |')
    print()

def is_winner(board, player):
    win_positions = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    return any(all(board[pos] == player for pos in combo) for combo in win_positions)

def is_full(board):
    return ' ' not in board

def minimax(board, depth, is_maximizing):
    if is_winner(board, AI):
        return 1
    if is_winner(board, HUMAN):
        return -1
    if is_full(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = AI
                score = minimax(board, depth+1, False)
                board[i] = ' '
                best_score = max(best_score, score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = HUMAN
                score = minimax(board, depth+1, True)
                board[i] = ' '
                best_score = min(best_score, score)
        return best_score

def best_move():
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == ' ':
            board[i] = AI
            score = minimax(board, 0, False)
            board[i] = ' '
            if score > best_score:
                best_score = score
                move = i
    return move

def play():
    print("Welcome to Unbeatable Tic-Tac-Toe!")
    print("You are X, AI is O.")
    print("Positions are from 1-9 (like numpad)\n")
    print(" 1 | 2 | 3 ")
    print(" ---+---+--- ")
    print(" 4 | 5 | 6 ")
    print(" ---+---+--- ")
    print(" 7 | 8 | 9 \n")

    while True:
        print_board(board)
        move = int(input("Enter your move (1-9): ")) - 1
        if board[move] != ' ':
            print("Spot already taken, try again!")
            continue
        board[move] = HUMAN

        if is_winner(board, HUMAN):
            print_board(board)
            print("🎉 You win! (Kya baat hai!)")
            break
        if is_full(board):
            print_board(board)
            print("😅 It's a tie!")
            break

        ai_move = best_move()
        board[ai_move] = AI

        if is_winner(board, AI):
            print_board(board)
            print("🤖 AI wins! (Haarna to tha hi 😎)")
            break
        if is_full(board):
            print_board(board)
            print("😅 It's a tie!")
            break

if __name__ == "__main__":
    play()
