import pygame
import random
import os
import math
from array import array

pygame.init()

try:
    pygame.mixer.init()
    SOUND_AVAILABLE = True
except pygame.error:
    SOUND_AVAILABLE = False

WIDTH = 800
HEIGHT = 640
CELL = 20
BOARD = pygame.Rect(20, 100, 760, 520)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ultimate Snake Game")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (15, 18, 25)
GREEN = (40, 220, 100)
DARK_GREEN = (20, 130, 70)
RED = (240, 70, 70)
YELLOW = (255, 210, 50)
BLUE = (70, 150, 255)
GRAY = (100, 110, 125)
PURPLE = (180, 100, 255)

font = pygame.font.SysFont("Arial", 25, bold=True)
small_font = pygame.font.SysFont("Arial", 18)
big_font = pygame.font.SysFont("Arial", 48, bold=True)

HIGH_SCORE_FILE = "highscore.txt"

difficulty = "Medium"
sound_enabled = True
music_enabled = True

high_score = 0

if os.path.exists(HIGH_SCORE_FILE):
    try:
        with open(HIGH_SCORE_FILE, "r") as file:
            high_score = int(file.read())
    except:
        high_score = 0


def save_data():
    with open(HIGH_SCORE_FILE, "w") as file:
        file.write(str(high_score))


def create_sound(frequency, duration=120, volume=0.25):
    if not SOUND_AVAILABLE:
        return None

    sample_rate = 22050
    samples = int(sample_rate * duration / 1000)
    sound_data = array("h")

    for i in range(samples):
        value = int(
            32767 * volume *
            math.sin(2 * math.pi * frequency * i / sample_rate)
        )
        sound_data.append(value)

    return pygame.mixer.Sound(buffer=sound_data)


eat_sound = create_sound(700)
bonus_sound = create_sound(1000)
gameover_sound = create_sound(180)


def play_sound(sound):
    if SOUND_AVAILABLE and sound_enabled and sound:
        sound.play()


def draw_text(text, font_type, color, x, y, center=True):
    surface = font_type.render(str(text), True, color)
    rect = surface.get_rect()

    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)

    screen.blit(surface, rect)


def draw_button(text, x, y, width=300, height=50, color=BLUE):
    rect = pygame.Rect(x, y, width, height)
    pygame.draw.rect(screen, color, rect, border_radius=12)
    draw_text(text, font, WHITE, rect.centerx, rect.centery)
    return rect


def random_position(excluded):
    available = []

    for x in range(BOARD.left, BOARD.right, CELL):
        for y in range(BOARD.top, BOARD.bottom, CELL):
            position = (x, y)

            if position not in excluded:
                available.append(position)

    return random.choice(available) if available else None


def start_game():
    global snake, direction, next_direction
    global food, bonus_food, bonus_timer
    global obstacles, score, level, foods_eaten
    global bonus_eaten, game_over, paused, last_move

    snake = [
        (200, 200),
        (180, 200),
        (160, 200)
    ]

    direction = (CELL, 0)
    next_direction = direction

    food = random_position(snake)
    bonus_food = None
    bonus_timer = 0

    obstacles = []
    score = 0
    level = 1
    foods_eaten = 0
    bonus_eaten = 0

    game_over = False
    paused = False
    last_move = pygame.time.get_ticks()


def get_speed():
    speeds = {
        "Easy": 7,
        "Medium": 11,
        "Hard": 16
    }

    return speeds[difficulty] + (level - 1) * 2


def create_bonus():
    global bonus_food, bonus_timer

    excluded = snake + obstacles + ([food] if food else [])
    bonus_food = random_position(excluded)
    bonus_timer = pygame.time.get_ticks() + 6000


def add_obstacle():
    excluded = snake + obstacles + ([food] if food else [])

    if bonus_food:
        excluded.append(bonus_food)

    position = random_position(excluded)

    if position:
        obstacles.append(position)


def update_game():
    global direction, next_direction
    global snake, food, bonus_food, bonus_timer
    global score, high_score, level
    global foods_eaten, bonus_eaten
    global game_over

    direction = next_direction

    head_x, head_y = snake[0]

    new_head = (
        head_x + direction[0],
        head_y + direction[1]
    )

    new_snake = [new_head] + snake[:-1]

    eating_food = new_head == food
    eating_bonus = new_head == bonus_food

    if eating_food or eating_bonus:
        new_snake.append(snake[-1])

    if (
        new_head[0] < BOARD.left or
        new_head[0] >= BOARD.right or
        new_head[1] < BOARD.top or
        new_head[1] >= BOARD.bottom
    ):
        game_over = True
        play_sound(gameover_sound)
        return

    if new_head in new_snake[1:] or new_head in obstacles:
        game_over = True
        play_sound(gameover_sound)
        return

    snake = new_snake

    if eating_food:
        score += 1
        foods_eaten += 1
        play_sound(eat_sound)

        food = random_position(snake + obstacles)

        if score > high_score:
            high_score = score
            save_data()

        new_level = score // 5 + 1

        if new_level > level:
            level = new_level
            add_obstacle()

        if score % 3 == 0:
            create_bonus()

    if eating_bonus:
        score += 5
        bonus_eaten += 1
        bonus_food = None
        bonus_timer = 0
        play_sound(bonus_sound)

        if score > high_score:
            high_score = score
            save_data()

        new_level = score // 5 + 1

        if new_level > level:
            level = new_level
            add_obstacle()

    if bonus_food and pygame.time.get_ticks() > bonus_timer:
        bonus_food = None

    if food is None:
        game_over = True


def draw_game():
    screen.fill(BLACK)

    pygame.draw.rect(screen, (25, 30, 40), BOARD)
    pygame.draw.rect(screen, GRAY, BOARD, 2)

    for x in range(BOARD.left, BOARD.right, CELL):
        pygame.draw.line(
            screen, (35, 40, 50),
            (x, BOARD.top),
            (x, BOARD.bottom)
        )

    for y in range(BOARD.top, BOARD.bottom, CELL):
        pygame.draw.line(
            screen, (35, 40, 50),
            (BOARD.left, y),
            (BOARD.right, y)
        )

    if food:
        pygame.draw.circle(
            screen,
            RED,
            (food[0] + CELL // 2, food[1] + CELL // 2),
            CELL // 2 - 2
        )

    if bonus_food:
        pulse = abs(math.sin(pygame.time.get_ticks() / 150)) * 4
        radius = int(CELL // 2 + pulse)

        pygame.draw.circle(
            screen,
            PURPLE,
            (bonus_food[0] + CELL // 2,
             bonus_food[1] + CELL // 2),
            radius
        )

    for obstacle in obstacles:
        pygame.draw.rect(
            screen,
            GRAY,
            (obstacle[0], obstacle[1], CELL, CELL),
            border_radius=4
        )

    for index, part in enumerate(snake):
        color = GREEN if index == 0 else DARK_GREEN

        pygame.draw.rect(
            screen,
            color,
            (part[0] + 1, part[1] + 1, CELL - 2, CELL - 2),
            border_radius=6
        )

        if index == 0:
            if direction == (CELL, 0):
                eyes = [
                    (part[0] + 14, part[1] + 5),
                    (part[0] + 14, part[1] + 14)
                ]

            elif direction == (-CELL, 0):
                eyes = [
                    (part[0] + 5, part[1] + 5),
                    (part[0] + 5, part[1] + 14)
                ]

            elif direction == (0, -CELL):
                eyes = [
                    (part[0] + 5, part[1] + 5),
                    (part[0] + 14, part[1] + 5)
                ]

            else:
                eyes = [
                    (part[0] + 5, part[1] + 14),
                    (part[0] + 14, part[1] + 14)
                ]

            for eye in eyes:
                pygame.draw.circle(screen, WHITE, eye, 2)

    draw_text(f"Score: {score}", font, WHITE, 90, 35)
    draw_text(f"High Score: {high_score}", font, YELLOW, 280, 35)
    draw_text(f"Level: {level}", font, GREEN, 475, 35)
    draw_text(f"Difficulty: {difficulty}", small_font, BLUE, 680, 35)

    draw_text(
        f"Food: {foods_eaten}   Bonus: {bonus_eaten}",
        small_font,
        WHITE,
        400,
        75
    )

    pause_color = YELLOW if not paused else GREEN

    draw_button(
        "RESUME" if paused else "PAUSE (P)",
        630, 65, 140, 35, pause_color
    )

    if paused:
        pygame.draw.rect(
            screen,
            BLACK,
            (180, 250, 440, 120),
            border_radius=15
        )

        draw_text("GAME PAUSED", big_font, YELLOW, 400, 290)
        draw_text("Press P to Resume", small_font, WHITE, 400, 340)


def draw_main_menu():
    screen.fill(BLACK)

    draw_text("SNAKE GAME", big_font, GREEN, 400, 100)
    draw_text("Choose an option", font, WHITE, 400, 170)

    draw_button("START GAME", 250, 220)
    draw_button("DIFFICULTY: " + difficulty, 250, 290)
    draw_button("SETTINGS", 250, 360)
    draw_button("EXIT", 250, 430)

    draw_text(f"High Score: {high_score}", font, YELLOW, 400, 540)


def draw_settings():
    screen.fill(BLACK)

    draw_text("SETTINGS", big_font, GREEN, 400, 110)

    draw_button(
        "Sound: ON" if sound_enabled else "Sound: OFF",
        250, 230
    )

    draw_button(
        "Music: ON" if music_enabled else "Music: OFF",
        250, 310
    )

    draw_button("BACK", 250, 410)


def draw_game_over():
    screen.fill(BLACK)

    draw_text("GAME OVER", big_font, RED, 400, 150)
    draw_text(f"Your Score: {score}", font, WHITE, 400, 240)
    draw_text(f"High Score: {high_score}", font, YELLOW, 400, 290)
    draw_text(f"Level Reached: {level}", font, GREEN, 400, 340)

    draw_button("PLAY AGAIN", 250, 430)
    draw_button("MAIN MENU", 250, 500)


menu = "main"
start_game()

running = True

while running:
    clock.tick(60)
    current_time = pygame.time.get_ticks()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if menu == "game":

                if event.key == pygame.K_ESCAPE:
                    menu = "main"

                elif event.key == pygame.K_p:
                    paused = not paused

                elif event.key == pygame.K_UP and direction != (0, CELL):
                    next_direction = (0, -CELL)

                elif event.key == pygame.K_DOWN and direction != (0, -CELL):
                    next_direction = (0, CELL)

                elif event.key == pygame.K_LEFT and direction != (CELL, 0):
                    next_direction = (-CELL, 0)

                elif event.key == pygame.K_RIGHT and direction != (-CELL, 0):
                    next_direction = (CELL, 0)

                elif event.key == pygame.K_r:
                    start_game()

            elif menu == "gameover":

                if event.key == pygame.K_RETURN:
                    start_game()
                    menu = "game"

                elif event.key == pygame.K_ESCAPE:
                    menu = "main"

        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos

            if menu == "main":

                if pygame.Rect(250, 220, 300, 50).collidepoint(pos):
                    start_game()
                    menu = "game"

                elif pygame.Rect(250, 290, 300, 50).collidepoint(pos):
                    levels = ["Easy", "Medium", "Hard"]

                    difficulty = levels[
                        (levels.index(difficulty) + 1) % 3
                    ]

                elif pygame.Rect(250, 360, 300, 50).collidepoint(pos):
                    menu = "settings"

                elif pygame.Rect(250, 430, 300, 50).collidepoint(pos):
                    running = False

            elif menu == "settings":

                if pygame.Rect(250, 230, 300, 50).collidepoint(pos):
                    sound_enabled = not sound_enabled

                elif pygame.Rect(250, 310, 300, 50).collidepoint(pos):
                    music_enabled = not music_enabled

                elif pygame.Rect(250, 410, 300, 50).collidepoint(pos):
                    menu = "main"

            elif menu == "game":

                if pygame.Rect(630, 65, 140, 35).collidepoint(pos):
                    paused = not paused

            elif menu == "gameover":

                if pygame.Rect(250, 430, 300, 50).collidepoint(pos):
                    start_game()
                    menu = "game"

                elif pygame.Rect(250, 500, 300, 50).collidepoint(pos):
                    menu = "main"

    if menu == "game" and not paused and not game_over:

        if current_time - last_move >= 1000 / get_speed():
            update_game()
            last_move = current_time

    if menu == "main":
        draw_main_menu()

    elif menu == "settings":
        draw_settings()

    elif menu == "game":
        draw_game()

    elif menu == "gameover":
        draw_game_over()

    if menu == "game" and game_over:
        menu = "gameover"

    pygame.display.flip()

pygame.quit()