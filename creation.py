import pygame
from characters import Superhero, Villain, Diamond

def create_characters(ground_y, superhero_img,villain_img, diamond_img):
    all_sprites = pygame.sprite.Group()
    diamond_group = pygame.sprite.Group()
    villain_group = pygame.sprite.Group()

    hero = Superhero(100, ground_y, superhero_img)
    all_sprites.add(hero)

    diamond_location = [(180,350),(320,250),(460,350),(200,250),(420,350)]
    for x, y in diamond_location:
        diamond = Diamond(x, y, diamond_img)
        all_sprites.add(diamond)
        diamond_group.add(diamond)

    villain = Villain(400, ground_y,5, villain_img)
    all_sprites.add(villain)
    villain_group.add(villain)

    return hero, villain, all_sprites, diamond_group, villain_group
