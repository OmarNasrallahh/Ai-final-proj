import pygame
import sys
import math
pygame.init()
WIDTH, HEIGHT = 600, 700
GRID = 3
CELL = WIDTH // GRID

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe - Impossible AI")

font = pygame.font.Font(None, 50)
small_font = pygame.font.Font(None, 36)

BG = (245, 245, 250)
LINE = (70, 70, 90)
X_COLOR = (66, 133, 244)
O_COLOR = (234, 67, 53)
board = [[' ' for _ in range(GRID)] for _ in range(GRID)]
current = 'X'
game_over = False
result_text = None


def draw_grid():
    screen.fill(BG)
    for i in range(1, GRID):
        pygame.draw.line(screen, LINE, (i * CELL, 0), (i * CELL, WIDTH), 5)
        pygame.draw.line(screen, LINE, (0, i * CELL), (WIDTH, i * CELL), 5)

def draw_marks():
    for r in range(GRID):
        for c in range(GRID):
            x = c * CELL + CELL // 2
            y = r * CELL + CELL // 2

            if board[r][c] == 'X':
                pygame.draw.line(screen, X_COLOR, (x-50, y-50), (x+50, y+50), 10)
                pygame.draw.line(screen, X_COLOR, (x+50, y-50), (x-50, y+50), 10)

            elif board[r][c] == 'O':
                pygame.draw.circle(screen, O_COLOR, (x, y), 60, 10)


def draw_status():
    text = result_text if game_over else f"Turn: {current}"

    img = font.render(text, True, (50, 50, 70))
    screen.blit(img, (WIDTH//2 - img.get_width()//2, WIDTH + 20))

    btn = pygame.Rect(WIDTH//2 - 80, WIDTH + 80, 160, 40)
    pygame.draw.rect(screen, (120, 120, 160), btn, border_radius=10)

    t = small_font.render("Restart", True, (255, 255, 255))
    screen.blit(t, (btn.centerx - t.get_width()//2, btn.centery - t.get_height()//2))

    return btn

def check_winner(b):
    for i in range(3):
        if b[i][0] == b[i][1] == b[i][2] != ' ':
            return b[i][0]
        if b[0][i] == b[1][i] == b[2][i] != ' ':
            return b[0][i]

    if b[0][0] == b[1][1] == b[2][2] != ' ':
        return b[0][0]

    if b[0][2] == b[1][1] == b[2][0] != ' ':
        return b[0][2]

    if all(b[r][c] != ' ' for r in range(3) for c in range(3)):
        return "Draw"

    return None


def get_result():
    res = check_winner(board)
    if res == 'O':
        return "AI Wins"
    elif res == 'X':
        return "Human Wins"
    elif res == "Draw":
        return "Draw"
    return None

def minimax(b, depth, is_max, alpha, beta):
    result = check_winner(b)

    if result == 'O':
        return 10 - depth
    if result == 'X':
        return depth - 10
    if result == "Draw":
        return 0

    if is_max:
        best = -math.inf
        for r in range(3):
            for c in range(3):
                if b[r][c] == ' ':
                    b[r][c] = 'O'
                    score = minimax(b, depth + 1, False, alpha, beta)
                    b[r][c] = ' '
                    best = max(best, score)
                    alpha = max(alpha, score)
                    if beta <= alpha:
                        break
        return best
    else:
        best = math.inf
        for r in range(3):
            for c in range(3):
                if b[r][c] == ' ':
                    b[r][c] = 'X'
                    score = minimax(b, depth + 1, True, alpha, beta)
                    b[r][c] = ' '
                    best = min(best, score)
                    beta = min(beta, score)
                    if beta <= alpha:
                        break
        return best

def best_move():
    best_score = -math.inf
    move = None

    for r in range(3):
        for c in range(3):
            if board[r][c] == ' ':
                board[r][c] = 'O'
                score = minimax(board, 0, False, -math.inf, math.inf)
                board[r][c] = ' '

                if score > best_score:
                    best_score = score
                    move = (r, c)

    return move

def reset():
    global board, current, game_over, result_text
    board = [[' ' for _ in range(GRID)] for _ in range(GRID)]
    current = 'X'
    game_over = False
    result_text = None

def main():
    global current, game_over, result_text

    clock = pygame.time.Clock()

    while True:
        mouse = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                btn = pygame.Rect(WIDTH//2 - 80, WIDTH + 80, 160, 40)

                if btn.collidepoint(mouse):
                    reset()

                elif not game_over and current == 'X':
                    r = mouse[1] // CELL
                    c = mouse[0] // CELL

                    if r < 3 and c < 3 and board[r][c] == ' ':
                        board[r][c] = 'X'
                        current = 'O'

        if current == 'O' and not game_over:
            pygame.time.delay(200)
            move = best_move()

            if move:
                r, c = move
                board[r][c] = 'O'

            current = 'X'

        result_text = get_result()
        if result_text:
            game_over = True

        draw_grid()
        draw_marks()
        btn = draw_status()
        pygame.display.flip()
        clock.tick(60)
if __name__ == "__main__":
    main()