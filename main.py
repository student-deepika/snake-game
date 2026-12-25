#new game
import asyncio
import pygame
import random
import sys

pygame.init()
print("snake game started")

# ---------------- SCREEN SETTINGS ----------------
WIDTH = 600
HEIGHT = 680
CELL = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Nokia Snake - Retro Arcade")

clock = pygame.time.Clock()

# ---------------- COLORS ----------------
BG = (12, 25, 20)
BOARD = (19, 45, 34)
GRID = (32, 68, 48)

GREEN = (65, 255, 120)
DARK_GREEN = (25, 150, 75)
WHITE = (245, 255, 245)
RED = (255, 65, 65)
GOLD = (255, 210, 70)
GREY = (140, 165, 150)

# ---------------- BOARD SETTINGS ----------------
BOARD_X = 20
BOARD_Y = 90
BOARD_W = 560
BOARD_H = 360

# ---------------- FONTS ----------------
title_font = pygame.font.SysFont("Arial", 30, bold=True)
font = pygame.font.SysFont("Arial", 22, bold=True)
small_font = pygame.font.SysFont("Arial", 16)

# ---------------- RESTART BUTTON ----------------
restart_button = pygame.Rect(190, 390, 220, 55)

# ---------------- SWIPE SETTINGS ----------------
touch_start = None
MIN_SWIPE_DISTANCE = 25


# ---------------- GAME RESET ----------------
def reset_game():
    global snake, direction, food, score, game_over

    snake = [
        (100, 190),
        (80, 190),
        (60, 190)
    ]

    direction = (CELL, 0)
    food = create_food()
    score = 0
    game_over = False


# ---------------- CREATE FOOD ----------------
def create_food():

    while True:

        x = random.randrange(
            BOARD_X,
            BOARD_X + BOARD_W,
            CELL
        )

        y = random.randrange(
            BOARD_Y,
            BOARD_Y + BOARD_H,
            CELL
        )

        position = (x, y)

        if position not in snake:
            return position


# ---------------- INITIAL VALUES ----------------
snake = []
direction = (CELL, 0)
food = None
score = 0
best_score = 0
game_over = False

reset_game()


# ---------------- CHANGE DIRECTION ----------------
def change_direction(new_direction):

    global direction

    # Prevent opposite direction movement

    if new_direction == (CELL, 0) and direction != (-CELL, 0):
        direction = new_direction

    elif new_direction == (-CELL, 0) and direction != (CELL, 0):
        direction = new_direction

    elif new_direction == (0, CELL) and direction != (0, -CELL):
        direction = new_direction

    elif new_direction == (0, -CELL) and direction != (0, CELL):
        direction = new_direction


# ---------------- HANDLE SWIPE ----------------
def handle_touch(start, end):

    if game_over:
        if restart_button.collidepoint(end):
            reset_game()
        return

    dx = end[0] - start[0]
    dy = end[1] - start[1]

    # Ignore very small movements
    if abs(dx) < MIN_SWIPE_DISTANCE and abs(dy) < MIN_SWIPE_DISTANCE:
        return

    # Horizontal swipe
    if abs(dx) > abs(dy):

        if dx > 0:
            change_direction((CELL, 0))

        else:
            change_direction((-CELL, 0))

    # Vertical swipe
    else:

        if dy > 0:
            change_direction((0, CELL))

        else:
            change_direction((0, -CELL))


# ---------------- DRAW BOARD ----------------
def draw_board():

    pygame.draw.rect(
        screen,
        BOARD,
        (BOARD_X, BOARD_Y, BOARD_W, BOARD_H),
        border_radius=12
    )

    # Grid lines
    for x in range(BOARD_X, BOARD_X + BOARD_W, CELL):

        pygame.draw.line(
            screen,
            GRID,
            (x, BOARD_Y),
            (x, BOARD_Y + BOARD_H)
        )

    for y in range(BOARD_Y, BOARD_Y + BOARD_H, CELL):

        pygame.draw.line(
            screen,
            GRID,
            (BOARD_X, y),
            (BOARD_X + BOARD_W, y)
        )

    pygame.draw.rect(
        screen,
        DARK_GREEN,
        (BOARD_X, BOARD_Y, BOARD_W, BOARD_H),
        2,
        border_radius=12
    )


# ---------------- DRAW SNAKE ----------------
def draw_snake():

    for index, part in enumerate(snake):

        x, y = part

        color = GREEN if index == 0 else DARK_GREEN

        pygame.draw.rect(
            screen,
            color,
            (x + 2, y + 2, CELL - 4, CELL - 4),
            border_radius=7
        )

    # Snake eyes
    head_x, head_y = snake[0]

    if direction == (CELL, 0):

        eyes = [
            (head_x + 14, head_y + 6),
            (head_x + 14, head_y + 14)
        ]

    elif direction == (-CELL, 0):

        eyes = [
            (head_x + 6, head_y + 6),
            (head_x + 6, head_y + 14)
        ]

    elif direction == (0, -CELL):

        eyes = [
            (head_x + 6, head_y + 6),
            (head_x + 14, head_y + 6)
        ]

    else:

        eyes = [
            (head_x + 6, head_y + 14),
            (head_x + 14, head_y + 14)
        ]

    for eye in eyes:
        pygame.draw.circle(screen, WHITE, eye, 2)


# ---------------- DRAW FOOD ----------------
def draw_food():

    x, y = food

    center = (
        x + CELL // 2,
        y + CELL // 2
    )

    # Outer glow
    pygame.draw.circle(
        screen,
        (110, 35, 35),
        center,
        12
    )

    # Food ball
    pygame.draw.circle(
        screen,
        RED,
        center,
        8
    )

    # Shine
    pygame.draw.circle(
        screen,
        WHITE,
        (center[0] - 3, center[1] - 3),
        2
    )


# ---------------- DRAW HEADER ----------------
def draw_header():

    title = title_font.render(
        "SNAKE GAME",
        True,
        GREEN
    )

    screen.blit(title, (20, 22))

    score_text = font.render(
        f"SCORE: {score}",
        True,
        WHITE
    )

    screen.blit(score_text, (350, 18))

    best_text = small_font.render(
        f"BEST: {best_score}",
        True,
        GOLD
    )

    screen.blit(best_text, (350, 48))


# ---------------- GAME OVER SCREEN ----------------
def draw_game_over():

    overlay = pygame.Surface(
        (WIDTH, HEIGHT),
        pygame.SRCALPHA
    )

    overlay.fill((0, 0, 0, 185))

    screen.blit(overlay, (0, 0))

    title = title_font.render(
        "GAME OVER!",
        True,
        RED
    )

    screen.blit(
        title,
        title.get_rect(center=(WIDTH // 2, 270))
    )

    final_score = font.render(
        f"Your Score: {score}",
        True,
        WHITE
    )

    screen.blit(
        final_score,
        final_score.get_rect(center=(WIDTH // 2, 330))
    )

    pygame.draw.rect(
        screen,
        GREEN,
        restart_button,
        border_radius=12
    )

    button_text = font.render(
        "RESTART",
        True,
        BG
    )

    screen.blit(
        button_text,
        button_text.get_rect(center=restart_button.center)
    )


# ---------------- MAIN GAME LOOP ----------------
async def main():

    global direction, food, score
    global game_over, best_score, touch_start

    while True:

        for event in pygame.event.get():

            # Quit game
            if event.type == pygame.QUIT:

                pygame.quit()
                return

            # ---------------- LAPTOP KEYBOARD ----------------
            if event.type == pygame.KEYDOWN:

                if game_over:

                    if event.key in (pygame.K_r, pygame.K_RETURN):
                        reset_game()

                else:

                    if event.key == pygame.K_UP:
                        change_direction((0, -CELL))

                    elif event.key == pygame.K_DOWN:
                        change_direction((0, CELL))

                    elif event.key == pygame.K_LEFT:
                        change_direction((-CELL, 0))

                    elif event.key == pygame.K_RIGHT:
                        change_direction((CELL, 0))

            # ---------------- MOUSE / TOUCH SWIPE ----------------

            if event.type == pygame.MOUSEBUTTONDOWN:

                touch_start = event.pos

            elif event.type == pygame.MOUSEBUTTONUP:

                if touch_start is not None:

                    handle_touch(
                        touch_start,
                        event.pos
                    )

                    touch_start = None

            # ---------------- DIRECT TOUCH EVENTS ----------------

            if event.type == pygame.FINGERDOWN:

                touch_start = (
                    int(event.x * WIDTH),
                    int(event.y * HEIGHT)
                )

            elif event.type == pygame.FINGERUP:

                if touch_start is not None:

                    touch_end = (
                        int(event.x * WIDTH),
                        int(event.y * HEIGHT)
                    )

                    handle_touch(
                        touch_start,
                        touch_end
                    )

                    touch_start = None

        # ---------------- SNAKE MOVEMENT ----------------
        if not game_over:

            head = (
                snake[0][0] + direction[0],
                snake[0][1] + direction[1]
            )

            snake.insert(0, head)

            # Eat food
            if head == food:

                score += 1

                best_score = max(
                    best_score,
                    score
                )

                food = create_food()

            else:

                snake.pop()

            # Wall collision
            if (
                head[0] < BOARD_X
                or head[0] >= BOARD_X + BOARD_W
                or head[1] < BOARD_Y
                or head[1] >= BOARD_Y + BOARD_H
            ):

                game_over = True

            # Self collision
            elif head in snake[1:]:

                game_over = True

        # ---------------- DRAW SCREEN ----------------
        screen.fill(BG)

        draw_header()
        draw_board()
        draw_food()
        draw_snake()

        # Controls information
        controls = small_font.render(
            "Swipe to move on mobile | Use ARROW KEYS on laptop",
            True,
            GREY
        )

        screen.blit(
            controls,
            controls.get_rect(center=(WIDTH // 2, 630))
        )

        if game_over:
            draw_game_over()

        pygame.display.flip()

        clock.tick(10)

        await asyncio.sleep(0)


# ---------------- START GAME ----------------
asyncio.run(main())
