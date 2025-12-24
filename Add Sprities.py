import pygame
import random 

pygame.init()

SPRITE_COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
BACKGROUND_COLOR_CHANGE_EVENT = pygame.USEREVENT + 2

Blue = pygame.Color("blue")
LightBlue = pygame.Color("lightblue")
Darkblue = pygame.Color("darkblue")

# Sprite color
YELLOW = pygame.Color("yellow")
MAGENTA = pygame.Color("magenta")
ORANGE = pygame.Color("orange")
WHITE = pygame.Color("white")

# Sprite class represeting the moving object
class Sprite(pygame.sprite.Sprite):
    # Constructor method
    def __init__(self, color, height, width):
        super().__init__()
        # Create the sprite's surface with dimensions and color
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        # Get the sprite's rect defining its position and size 
        self.rect = self.image.get_rect()
        # Set initial velocity with random ditection
        self.velocity = [random.choice([-1, 1 ]), random.chice([-1, 1])]


class Sprite(pygame.sprite.Sprite):

    # Method to update the sprite's position
    def update(self):
        # Move the sprite by its velocity
        self.rect.move_ip(self.velocity)
        # Flag to track if the sprite hits  BOUNDARY
        boundary_hits = False
        # Check for collision with left or right boundaries and reverse direction
        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True
             # Check for collision with top or bottom boundaries and reverse direction
        if self.rect.top <= 0 or self.rect.bottom >= 400:
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True
        # If a boundary was hit, post events to change colors
        if boundary_hit:
            pygame.event.post(pygame.event.Event(SPRITE_COLOR_CHANGE_EVENT))
            pygame.event.post(pygame.event.Event(BACKGROUND_COLOR_CHANGE_EVENT))

    # Method to change the sprite's color
    def change_color(self):
        self.image.fill(random.choice([YELLOW, MAGENTA, ORANGE, WHITE]))
    