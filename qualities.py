import pygame

superhero_size = (60, 60)
villain_size = (60, 60)
diamond_size = (35, 35)

def make_images():
    superhero_img = pygame.image.load("superhero.png").convert_alpha()
    superhero_img = pygame.transform.scale(superhero_img, superhero_size)
    
    villain_img = pygame.image.load("villain.png").convert_alpha()
    villain_img = pygame.transform.scale(villain_img, villain_size)
    
    diamond_img = pygame.image.load("diamond.png").convert_alpha()
    diamond_img = pygame.transform.scale(diamond_img, diamond_size)

    return superhero_img, villain_img, diamond_img
    