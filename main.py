import pygame
from qualities import make_images
from creation import create_characters


pygame.init()

WIDTH = 600
HEIGHT = 800
GROUND_Y = 500

screen = pygame.display.set_mode((WIDTH,HEIGHT))

pygame.display.set_caption("Who wins?")
clock = pygame.time.Clock()
superhero_img, villain_img, diamond_img = make_images()
hero, villain, all_sprites, diamond_group, villain_group = create_characters(GROUND_Y, superhero_img, villain_img, diamond_img)


SKY = (135, 206, 235)
GROUND = (34, 139, 34)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 200, 0)

score = 0
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(SKY)
    pygame.draw.rect(screen, GROUND, (0, GROUND_Y, WIDTH, HEIGHT - GROUND_Y)) 
    hero.update(WIDTH, HEIGHT)
    villain.update(WIDTH)
    for diamond in diamond_group:
        if hero.rect.colliderect(diamond.rect):
            diamond_group.remove(diamond)
            all_sprites.remove(diamond)
            score += 1
            print(f"The score is: {score}")

    if hero.rect.colliderect(villain.rect):
        print("Game Over! You lost!")
        running = False

    if len(diamond_group) == 0:
        print("Congratulations! You collected all the diamonds! Your score is:", score)
        running = False
         
    all_sprites.draw(screen)


    pygame.display.flip()
    clock.tick(60)

pygame.quit()