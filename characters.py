import pygame

class Superhero(pygame.sprite.Sprite):
    def __init__(self,x,y, image):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect(center=(x,y))
        self.speed = 5

    def update(self,screen_width, screen_height):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += self.speed

        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > screen_width:
            self.rect.right = screen_width
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > screen_height:
            self.rect.bottom = screen_height

class Diamond(pygame.sprite.Sprite):
    def __init__(self, x, y,image):
            super().__init__()
            self.image = image
            self.rect = self.image.get_rect(center=(x, y))

class Villain(pygame.sprite.Sprite):
    def __init__(self, x, y, speed,image):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = speed

    def update(self, screen_width):
        self.rect.x += self.speed
        if self.rect.left < 0 or self.rect.right > screen_width:
            self.speed = -self.speed
            self.image = pygame.transform.flip(self.image, True, False)