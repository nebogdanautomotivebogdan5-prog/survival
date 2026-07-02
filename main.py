import pygame
import requests
from io import BytesIO
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Survival Game")

def load_image(url, size=None):
    response = requests.get(url)
    img_data = BytesIO(response.content)
    img = pygame.image.load(img_data)
    if size:
        img = pygame.transform.scale(img, size)
    return img

# ⚠️ Постав свої реальні лінки на картинки
bg_img = load_image("https://example.com/forest.jpg", (WIDTH, HEIGHT))
player_img = load_image("https://example.com/player.png", (60, 60))
enemy_img = load_image("https://example.com/enemy.png", (50, 50))

player = pygame.Rect(400, 300, 60, 60)
enemies = [pygame.Rect(random.randint(0, WIDTH-50), random.randint(0, HEIGHT-50), 50, 50) for _ in range(3)]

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

    win.blit(bg_img, (0, 0))
    win.blit(player_img, (player.x, player.y))

    for e in enemies:
        win.blit(enemy_img, (e.x, e.y))

    pygame.display.update()

pygame.quit()
