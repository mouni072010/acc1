import pygame


SCREEN_WIDTH, SCREEN_HEIGHT = 600, 400
SPRITE_WIDTH, SPRITE_HEIGHT = 50, 50
MOVEMENT_SPEED = 5


pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Two Rectangular Sprites")

clock = pygame.time.Clock()


class RectSprite(pygame.sprite.Sprite):
    def __init__(self, color, x, y, width, height):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

    def move(self, x_change, y_change):
       
        self.rect.x = max(0, min(self.rect.x + x_change, SCREEN_WIDTH - self.rect.width))
        self.rect.y = max(0, min(self.rect.y + y_change, SCREEN_HEIGHT - self.rect.height))

player_sprite = RectSprite(pygame.Color('blue'), 100, 100, SPRITE_WIDTH, SPRITE_HEIGHT)


static_sprite = RectSprite(pygame.Color('red'), 400, 200, SPRITE_WIDTH, SPRITE_HEIGHT)

all_sprites = pygame.sprite.Group()
all_sprites.add(player_sprite, static_sprite)


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    x_change = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * MOVEMENT_SPEED
    y_change = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * MOVEMENT_SPEED
    player_sprite.move(x_change, y_change)

   
    screen.fill((30, 30, 30)) 
    all_sprites.draw(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
