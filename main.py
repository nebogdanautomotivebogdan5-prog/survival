import pygame
import requests
from io import BytesIO
import random

pygame.init()

# Вікно
WIDTH, HEIGHT = 800, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Survival Game з фоном і ворогом")

# Завантаження картинки по URL
def load_image_from_url(url, size=None):
    response = requests.get(url)
    img_data = BytesIO(response.content)
    img = pygame.image.load(img_data)
    if size:
        img = pygame.transform.scale(img, size)
    return img

# Приклади (постав свої лінки на картинки)
bg_img = load_image_from_url("https://example.com/background.jpg", (WIDTH, HEIGHT))
player_img = load_image_from_url("https://example.com/player.png", (60, 60))
enemy_img = load_image_from_url("https://example.com/enemy.png", (50, 50))

# Гравець
player = pygame.Rect(400, 300, 60, 60)

# Вороги
enemies = [pygame.Rect(random.randint(0, WIDTH-50), random.randint(0, HEIGHT-50), 50, 50) for _ in range(5)]

clock = pygame.time.Clock()
running = True

while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]: player.y -= 5
    if keys[pygame.K_s]: player.y += 5
    if keys[pygame.K_a]: player.x -= 5
    if keys[pygame.K_d]: player.x += 5

    # Малювання
    win.blit(bg_img, (0, 0))  # фон
    win.blit(player_img, (player.x, player.y))  # гравець

    for e in enemies:
        win.blit(enemy_img, (e.x, e.y))  # вороги

    pygame.display.update()

pygame.quit()
