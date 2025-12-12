import pygame
pygame.init()


STATUS_HEIGHT = 40
BOARD_HEIGHT = 400
WIDTH = 400 
HEIGHT = STATUS_HEIGHT + BOARD_HEIGHT

ROWS, COLS = 3, 3
LINE_COLOR = (0, 0, 0)
BG_COLOR = (240, 240, 240)

CELL_SIZE = WIDTH // COLS

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe")

board = [[None for _ in range(COLS)] for _ in range(ROWS)]
current_player = "X"
running = True
winner = None
changeDetected = False

def draw_grid():
    screen.fill(BG_COLOR)
    # vertical lines
    pygame.draw.line(screen, LINE_COLOR, (CELL_SIZE, 0+STATUS_HEIGHT), (CELL_SIZE, HEIGHT), 3)
    pygame.draw.line(screen, LINE_COLOR, (2 * CELL_SIZE, 0+STATUS_HEIGHT), (2 * CELL_SIZE, HEIGHT), 3)
    # horizontal lines
    pygame.draw.line(screen, LINE_COLOR, (0, CELL_SIZE+STATUS_HEIGHT), (WIDTH, CELL_SIZE+STATUS_HEIGHT), 3)
    pygame.draw.line(screen, LINE_COLOR, (0, 2 * CELL_SIZE+STATUS_HEIGHT), (WIDTH, 2 * CELL_SIZE+STATUS_HEIGHT), 3)

def draw_marks():
    font = pygame.font.SysFont(None, 80)
    for r in range(ROWS):
        for c in range(COLS):
            mark = board[r][c]
            if mark:
                text = font.render(mark, True, (0, 0, 0))
                rect = text.get_rect(center=((c * CELL_SIZE + CELL_SIZE // 2),
                                             (r * CELL_SIZE + CELL_SIZE// 2) + STATUS_HEIGHT))
                screen.blit(text, rect)


def check_winner():
    # rows
    for r in range(ROWS):
        if board[r][0] and board[r][0] == board[r][1] == board[r][2]:
            return board[r][0]
    # cols
    for c in range(COLS): 
        if board[0][c] and board[0][c] == board[1][c] == board[2][c]:
            return board[0][c]
    # diagonals
    if board[1][1] and board[0][0] == board[1][1] == board[2][2]:
        return board[1][1]
    if board[1][1] and board[0][2] == board[1][1] == board[2][0]:
        return board[1][1]
    return None


def debug_data():
    print("-" * 13)
    for row in range(ROWS):
        print("| ", end="")
        for col in range(COLS):
            print(f"{board[row][col] if board[row][col] else " "} | ", end="")
        print("")


def draw_status():
    font = pygame.font.SysFont(None, 40)
    if winner == "Draw":
        message = "Draw! Press R to restart"
    elif winner in ("X", "O"):
        message = f"{winner} wins! Press R to restart"
    else:
        message = f"Turn: {current_player}"

    text = font.render(message, True, (0, 0, 0))
    rect = text.get_rect(center=(WIDTH // 2, 20))
    screen.blit(text, rect)


while running:
    event = pygame.event.wait()

    if event.type == pygame.QUIT:
        running = False

    elif event.type == pygame.KEYDOWN and event.key == pygame.K_q:
        # quite game
        running = False

    elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
        # reset game
        board = [[None for _ in range(COLS)] for _ in range(ROWS)]
        current_player = "X"
        winner = None

    elif event.type == pygame.MOUSEBUTTONDOWN and not winner:
        x, y = event.pos
        col = x // CELL_SIZE
        row = (y - STATUS_HEIGHT) // CELL_SIZE
        if board[row][col] is None:
            board[row][col] = current_player
            winner = check_winner()
            if not winner:
                # check draw
                filled = all(all(cell is not None for cell in row_) for row_ in board)
                if filled:
                    winner = "Draw"
                else:
                    current_player = "O" if current_player == "X" else "X"
            changeDetected = True
        debug_data()

    draw_grid()
    draw_marks()
    draw_status()
    pygame.display.flip()
    

pygame.quit()