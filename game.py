import random
import time
board = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

def choose_symbol():
    player = input("Wybierz kółko lub krzyżyk: 'o' lub 'x': ")
    while player not in ["o","x"]:
        player = input("Spróbuj ponownie: 'o' lub 'x': ")
    return player

def choose_bot(player):
    if player == "x": bot = "o"
    elif player == "o": bot = "x"
    print(f"grasz jako {player.upper()}, twój bot to {bot.upper()}")
    return bot

def player_move():
    while True:
        player_choose = input("Wybierz pole, najpierw w osi X, poźniej osi Y (np '1, 3'): ")
        player_choose = player_choose.replace(",", " ")
        row,col  = map(int, player_choose.split())
        if row >= 1 and row <= 3 and col >= 1 and col <= 3:
            row -= 1
            col -= 1
            if board[row][col] == " ":
                print(f"player zagrał: {row + 1}, {col + 1}")
                return row, col

def bot_move():
    while True:
        bot_choose_X = random.randint(0,2)
        bot_choose_Y = random.randint(0,2)
        if board[bot_choose_X][bot_choose_Y] == " ":
            print(f"Bot zagrał: {bot_choose_X + 1}, {bot_choose_Y + 1}")
            return bot_choose_X, bot_choose_Y

def drawing_field():
    print(f"{board[0][0]}|{board[0][1]}|{board[0][2]}")
    print("-----")
    print(f"{board[1][0]}|{board[1][1]}|{board[1][2]}")
    print("-----")
    print(f"{board[2][0]}|{board[2][1]}|{board[2][2]}")

def check_winner(turn):
    if board[0][0] == board[0][1] == board[0][2] != " ":
        return board[0][0]
    if board[1][0] == board[1][1] == board[1][2] != " ":
        return board[1][0]
    if board[2][0] == board[2][1] == board[2][2] != " ":
        return board[2][0]

    if board[0][0] == board[1][0] == board[2][0] != " ":
        return board[0][0]
    if board[0][1] == board[1][1] == board[2][1] != " ":
        return board[0][1]
    if board[0][2] == board[1][2] == board[2][2] != " ":
        return board[0][2]

    if board[0][0] == board[1][1] == board[2][2] != " ":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != " ":
        return board[0][2]

    if turn == 9:
        return "REMIS"

def main():
    turn = 0
    player_symbol = choose_symbol()
    bot_symbol = choose_bot(player_symbol)
    while True:
        player_field = player_move()
        player_row = player_field[0]
        player_col = player_field[1]
        board[player_row][player_col] = player_symbol
        turn +=1

        drawing_field()
        winner = check_winner(turn)
        if winner and winner != "REMIS":
            print(f"Koniec gry! Zwycięzca to: {winner}")
            break
        elif winner == "REMIS":
            print(winner)
            break

        time.sleep(2)

        bot_field = bot_move()
        bot_row = bot_field[0]
        bot_col = bot_field[1]
        board[bot_row][bot_col] = bot_symbol
        turn +=1

        drawing_field()
        winner = check_winner(turn)
        if winner and winner != "REMIS":
            print(f"Koniec gry! Zwycięzca to: {winner}")
            break
        elif winner == "REMIS":
            print(winner)
            break

if __name__ == "__main__":
    main()