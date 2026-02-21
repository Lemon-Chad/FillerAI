
colors = ["R", "G", "Y", "B", "P", "O"]
digits = {
    "R": 0,
    "G": 1,
    "Y": 2,
    "B": 3,
    "P": 4,
    "O": 5
}
PLAYER_1_CORNER = 48
PLAYER_2_CORNER = 7
MAX_DEPTH = 15

# Board is 7 rows by 8 cols
def game_from_input():
    board = []
    for i in range(7):
        row = input()
        for r in row:
            board.append(digits[r])
    return board

def game_from_file(filename):
    with open(filename) as f:
        board = []
        for line in f:
            for r in line[:-1]:
                board.append(digits[r])
    return board

def print_board(board):
    for i in range(7):
        for j in range(8):
            print(colors[board[i*8+j]], end=" ")
        print()

def available_moves(board):
    # Cannot be either players color
    # One player starts at (0, 7)
    # Other player starts at (8, 0)
    colors = [0,1,2,3,4,5]
    colors.remove(board[PLAYER_1_CORNER])
    colors.remove(board[PLAYER_2_CORNER])
    return colors

def good_moves(board, pos):
    colors = set()
    color = board[pos]
    seen = [ False for _ in range(56) ]
    blob = [ pos ]
    seen[pos] = True
    while len(blob) > 0:
        pos = blob.pop()
        col = pos % 8
        row = (pos - col) / 8
        if col > 0 and not seen[pos-1]:
            if board[pos-1] == color:
                blob.append(pos-1)
            else:
                colors.add(board[pos-1])
            seen[pos-1] = True
        if col < 7 and not seen[pos+1]:
            if board[pos+1] == color:
                blob.append(pos+1)
            else:
                colors.add(board[pos+1])
            seen[pos+1] = True
        if row > 0 and not seen[pos-8]:
            if board[pos-8] == color:
                blob.append(pos-8)
            else:
                colors.add(board[pos-8])
            seen[pos-8] = True
        if row < 6 and not seen[pos+8]:
            if board[pos+8] == color:
                blob.append(pos+8)
            else:
                colors.add(board[pos+8])
            seen[pos+8] = True
    
    if board[PLAYER_1_CORNER] in colors:
        colors.remove(board[PLAYER_1_CORNER])
    if board[PLAYER_2_CORNER] in colors:
        colors.remove(board[PLAYER_2_CORNER])
    return colors

def scan_board(board, pos):
    # Return entire blob of color
    # x, y is the starting point
    color = board[pos]
    seen = [ False for _ in range(56) ]
    found = [ pos ]
    blob = [ pos ]
    seen[pos] = True
    while len(blob) > 0:
        pos = blob.pop()
        col = pos % 8
        row = (pos - col) / 8
        if col > 0 and board[pos-1] == color and not seen[pos-1]:
            blob.append(pos-1)
            seen[pos-1] = True
            found.append(pos-1)
        if col < 7 and board[pos+1] == color and not seen[pos+1]:
            blob.append(pos+1)
            seen[pos+1] = True
            found.append(pos+1)
        if row > 0 and board[pos-8] == color and not seen[pos-8]:
            blob.append(pos-8)
            seen[pos-8] = True
            found.append(pos-8)
        if row < 6 and board[pos+8] == color and not seen[pos+8]:
            blob.append(pos+8)
            seen[pos+8] = True
            found.append(pos+8)
    return found

def score_board(board):
    return len(scan_board(
        board,
        PLAYER_1_CORNER
    )) - len(scan_board(
        board,
        PLAYER_2_CORNER
    ))

def make_move(board, color, pos):
    places = scan_board(board, pos)
    new_board = board[:]
    for p in places:
        new_board[p] = color
    return new_board

def game_over(board):
    return len(scan_board(board, PLAYER_1_CORNER)) + \
        len(scan_board(board, PLAYER_2_CORNER)) == 56

def minimax(board, depth, maximizing_player, alpha=float("-inf"), beta=float("inf")):
    if game_over(board) or depth == 0:
        return None, score_board(board)

    if maximizing_player:
        best_val = -float("inf")
        best_move = None
        for color in good_moves(board, PLAYER_1_CORNER):
            new_board = make_move(board, color, PLAYER_1_CORNER)
            move, val = minimax(new_board, depth-1, False, alpha, beta)
            if val > best_val:
                best_move, best_val = color, val
                alpha = max(alpha, val)
                if beta < alpha:
                    break
        return best_move, best_val
    else:
        best_val = float("inf")
        best_move = None
        for color in good_moves(board, PLAYER_2_CORNER):
            new_board = make_move(board, color, PLAYER_2_CORNER)
            move, val = minimax(new_board, depth-1, True, alpha, beta)
            if val < best_val:
                best_move, best_val = color, val
                beta = min(beta, val)
                if beta < alpha:
                    break
        return best_move, best_val

game = game_from_file("game.txt")
while not game_over(game):
    print_board(game)
    print(score_board(game))
    print(" ".join([ colors[x] for x in available_moves(game) ]))
    move = input()
    while (move not in digits) or (digits[move] not in available_moves(game)):
        move = input()
    # move, _ = minimax(game, MAX_DEPTH, True)
    game = make_move(game, move, PLAYER_1_CORNER)
    # print("AI1 move: " + colors[move])
    # print()

    if game_over(game):
        break
    
    print_board(game)
    print(score_board(game))
    print(" ".join([ colors[x] for x in available_moves(game) ]))
    move, _ = minimax(game, MAX_DEPTH, False)
    game = make_move(game, move, PLAYER_2_CORNER)
    print("AI2 move: " + colors[move])
    print()

print_board(game)
print(score_board(game))
