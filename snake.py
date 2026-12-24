



import pygame
import random
import sys

pygame.init()

# ---------------- SCREEN SETTINGS ----------------

WIDTH = 600
HEIGHT = 400
CELL = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Nokia Snake Game")

clock = pygame.time.Clock()

# ---------------- COLORS ----------------

BLACK = (15, 20, 15)
GREEN = (0, 220, 70)
DARK_GREEN = (0, 130, 40)
WHITE = (255, 255, 255)
RED = (255, 60, 60)
YELLOW = (255, 220, 80)
GRAY = (170, 170, 170)

# ---------------- FONTS ----------------

font = pygame.font.SysFont("Arial", 30, bold=True)
small_font = pygame.font.SysFont("Arial", 20)
title_font = pygame.font.SysFont("Arial", 45, bold=True)

# ---------------- BUTTONS ----------------

start_button = pygame.Rect(210, 220, 180, 55)
restart_button = pygame.Rect(210, 240, 180, 55)

# ---------------- GAME STATES ----------------

START = "start"
PLAYING = "playing"
GAME_OVER = "game_over"

state = START

score = 0
high_score = 0

# ---------------- SNAKE SETTINGS ----------------

snake = []
direction = (CELL, 0)
next_direction = (CELL, 0)

food = (0, 0)


# ---------------- CREATE FOOD ----------------

def create_food():

    while True:

        position = (
            random.randrange(0, WIDTH, CELL),
            random.randrange(0, HEIGHT, CELL)
        )

        if position not in snake:
            return position


# ---------------- RESTART GAME ----------------

def restart_game():

    global snake, direction, next_direction
    global food, score, state

    snake = [
        (300, 200),
        (280, 200),
        (260, 200)
    ]

    direction = (CELL, 0)
    next_direction = (CELL, 0)

    score = 0

    food = create_food()

    state = PLAYING


# ---------------- DRAW TEXT ----------------

def draw_text(text, font_style, color, x, y):

    image = font_style.render(text, True, color)

    rect = image.get_rect(center=(x, y))

    screen.blit(image, rect)


# ---------------- DRAW BUTTON ----------------

def draw_button(rect, text):

    pygame.draw.rect(
        screen, GREEN, rect, border_radius=12
    )

    pygame.draw.rect(
        screen, WHITE, rect, 2, border_radius=12
    )

    draw_text(
        text, small_font, BLACK,
        rect.centerx, rect.centery
    )


# ---------------- DRAW SNAKE ----------------

def draw_snake():

    for index, part in enumerate(snake):

        x, y = part

        color = GREEN if index == 0 else DARK_GREEN

        pygame.draw.rect(
            screen,
            color,
            (x, y, CELL, CELL),
            border_radius=8
        )

        # Snake eyes

        if index == 0:

            if direction == (CELL, 0):

                eyes = [
                    (x + 14, y + 5),
                    (x + 14, y + 14)
                ]

            elif direction == (-CELL, 0):

                eyes = [
                    (x + 5, y + 5),
                    (x + 5, y + 14)
                ]

            elif direction == (0, -CELL):

                eyes = [
                    (x + 5, y + 5),
                    (x + 14, y + 5)
                ]

            else:

                eyes = [
                    (x + 5, y + 14),
                    (x + 14, y + 14)
                ]

            for eye in eyes:

                pygame.draw.circle(
                    screen, WHITE, eye, 3
                )


# ---------------- DRAW FOOD ----------------

def draw_food():

    x, y = food

    pygame.draw.circle(
        screen,
        RED,
        (x + CELL // 2, y + CELL // 2),
        9
    )

    pygame.draw.circle(
        screen,
        YELLOW,
        (x + 7, y + 6),
        3
    )


# ---------------- START SCREEN ----------------

def draw_start_screen():

    screen.fill(BLACK)

    draw_text(
        "NOKIA SNAKE",
        title_font, GREEN, 300, 100
    )

    draw_text(
        "Welcome to Classic Snake Game",
        small_font, WHITE, 300, 165
    )

    draw_button(start_button, "START GAME")

    draw_text(
        "Use Arrow Keys to Play",
        small_font, GRAY, 300, 320
    )


# ---------------- GAME OVER SCREEN ----------------

def draw_game_over():

    screen.fill(BLACK)

    draw_text(
        "GAME OVER!",
        title_font, RED, 300, 100
    )

    draw_text(
        f"Your Score: {score}",
        font, WHITE, 300, 165
    )

    draw_text(
        f"High Score: {high_score}",
        small_font, YELLOW, 300, 205
    )

    draw_button(restart_button, "RESTART")

    draw_text(
        "Press R to Restart",
        small_font, GRAY, 300, 330
    )


# ---------------- INITIAL GAME ----------------

snake = [
    (300, 200),
    (280, 200),
    (260, 200)
]

food = create_food()

# Snake movement event
MOVE_EVENT = pygame.USEREVENT + 1

pygame.time.set_timer(MOVE_EVENT, 120)

running = True


# ---------------- MAIN GAME LOOP ----------------

while running:

    for event in pygame.event.get():

        # Exit game
        if event.type == pygame.QUIT:

            running = False

        # Mouse controls
        if event.type == pygame.MOUSEBUTTONDOWN:

            if state == START:

                if start_button.collidepoint(event.pos):

                    restart_game()

            elif state == GAME_OVER:

                if restart_button.collidepoint(event.pos):

                    restart_game()

        # Keyboard controls
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:

                running = False

            # Restart using R
            if state == GAME_OVER and event.key == pygame.K_r:

                restart_game()

            # Start using Enter
            elif state == START and event.key == pygame.K_RETURN:

                restart_game()

            elif state == PLAYING:

                if event.key == pygame.K_UP:

                    if direction != (0, CELL):
                        next_direction = (0, -CELL)

                elif event.key == pygame.K_DOWN:

                    if direction != (0, -CELL):
                        next_direction = (0, CELL)

                elif event.key == pygame.K_LEFT:

                    if direction != (CELL, 0):
                        next_direction = (-CELL, 0)

                elif event.key == pygame.K_RIGHT:

                    if direction != (-CELL, 0):
                        next_direction = (CELL, 0)

        # ---------------- SNAKE MOVEMENT ----------------

        if event.type == MOVE_EVENT and state == PLAYING:

            direction = next_direction

            head = (
                snake[0][0] + direction[0],
                snake[0][1] + direction[1]
            )

            # Wall collision
            wall_hit = (
                head[0] < 0 or head[0] >= WIDTH
                or head[1] < 40 or head[1] >= HEIGHT
            )

            # Self collision
            self_hit = head in snake[:-1]

            if wall_hit or self_hit:

                high_score = max(high_score, score)

                state = GAME_OVER

            else:

                snake.insert(0, head)

                # Food collision
                if head == food:

                    score += 1

                    food = create_food()

                else:

                    snake.pop()

    # ---------------- DISPLAY ----------------

    if state == START:

        draw_start_screen()

    elif state == PLAYING:

        screen.fill(BLACK)

        # Score
        draw_text(
            f"SCORE: {score}",
            small_font, WHITE, 75, 20
        )

        draw_text(
            f"BEST: {high_score}",
            small_font, YELLOW, 510, 20
        )

        # Border
        pygame.draw.rect(
            screen,
            GREEN,
            (0, 40, WIDTH, HEIGHT - 40),
            2
        )

        draw_snake()

        draw_food()

    elif state == GAME_OVER:

        draw_game_over()

    pygame.display.update()

    clock.tick(60)


# ---------------- QUIT ----------------

pygame.quit()
sys.exit()
