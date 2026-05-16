import pygame
import random
import sys
import os

pygame.init()

# 화면 설정
WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pirate Treasure Hunt")

# 색깔
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (100, 180, 255)
RED = (255, 100, 100)
GREEN = (100, 200, 100)

# 폰트
title_font = pygame.font.SysFont(None, 60)
font = pygame.font.SysFont(None, 40)
small_font = pygame.font.SysFont(None, 30)

# 📂 이미지 불러오기
script_dir = os.path.dirname(os.path.abspath(__file__))

ship_img = pygame.image.load(os.path.join(script_dir, "pirate-ship.png"))
island_img = pygame.image.load(os.path.join(script_dir, "island.webp"))
treasure_img = pygame.image.load(os.path.join(script_dir, "treasure.png"))

# 크기 조정
ship_img = pygame.transform.scale(ship_img, (120, 80))
island_img = pygame.transform.scale(island_img, (150, 100))
treasure_img = pygame.transform.scale(treasure_img, (80, 80))

# 게임 변수
treasure_island = random.randint(1, 100)
user_input = ""
message = "Enter a number from 1 to 100"
count = 0
game_clear = False

clock = pygame.time.Clock()

# 게임 루프
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN and not game_clear:
            # 숫자 입력
            if event.unicode.isdigit():
                user_input += event.unicode

            # 지우기
            elif event.key == pygame.K_BACKSPACE:
                user_input = user_input[:-1]

            # 엔터 입력
            elif event.key == pygame.K_RETURN:
                if user_input != "":
                    guess = int(user_input)
                    count += 1

                    if guess > treasure_island:
                        message = "Down!"
                    elif guess < treasure_island:
                        message = "Up!"
                    else:
                        message = "Treasure!"
                        game_clear = True

                    user_input = ""

    # 배경
    screen.fill(BLUE)

    # 🏴‍☠️ 해적선
    screen.blit(ship_img, (50, 300))

    # 🏝️ 섬
    screen.blit(island_img, (600, 280))

    # 제목
    title = title_font.render("Pirate Treasure Hunt", True, BLACK)
    screen.blit(title, (220, 40))

    # 입력 안내
    info = font.render("Enter a number", True, BLACK)
    screen.blit(info, (240, 120))

    # 입력창
    pygame.draw.rect(screen, WHITE, (250, 180, 300, 60))
    input_text = font.render(user_input, True, BLACK)
    screen.blit(input_text, (270, 195))

    # 메시지
    color = GREEN if game_clear else BLACK
    msg = font.render(message, True, color)
    screen.blit(msg, (280, 260))

    # 시도 횟수
    count_text = small_font.render(f"Try: {count}", True, BLACK)
    screen.blit(count_text, (20, 20))

    # 💎 정답 맞추면 보물 등장
    if game_clear:
        screen.blit(treasure_img, (360, 350))

        answer = small_font.render(f"Correct: {treasure_island}", True, RED)
        screen.blit(answer, (320, 320))

    pygame.display.flip()
    clock.tick(30)