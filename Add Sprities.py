import pygame
import random 

pygame.init()

SPRITE_COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
BACKGROUND_COLOR_CHANGE_EVENT = pygame.USEREVENT + 2

BLUE = pygame.Color("blue")
LIGHTBLUE = pygame.Color("lightblue")
DARKBLUE = pygame.Color("darkblue")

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
    
    # Function to change the bg color
    def change_background_color():
        global bg_color
        bg_color = random.choice([BLUE, LIGHTBLUE, DARKBLUE])


        # Create a group to hold the sprite 
        all_sprite_list = pygame.sprite.Group()
        # Instantiane the sprite
        sp1 = Sprite(WHITE,20,30)
        # Randomly position the sprite
        sp1.rect.x = random.randint(0, 480)
        sp1.rect.y = random.randint(0, 370)
        # Add the sprite to the group
        all_sprite_list.add(sp1)

        sp2 = Sprite(WHITE,20,30)
        # Randomly position the sprite
        sp2.rect.x = random.randint(0, 480)
        sp2.rect.y = random.randint(0, 370)
        # Add the sprite to the group
        all_sprite_list.add(sp2)

    # Create the game window 
    screen = pygame.display.set_mode((500, 400))
    # Set the window title 
    pygame.display.set_caption("Colorful Bounce")
    # Set the ititial bg color
    bg_color = BLUE
    # Apply the bg color
    screen.fill(bg_color)


    # Game Loop control flag
    exit = False# Create a clock object to control frame rate
    clock = pygame.time.Clock()

    # Main game loop
    while not exit:
        # Event handling loop
        for event in pygame.event.get():
            # if the window's close button is clicked, exit the game
            if event.type == pygame.QUIT:
                exit = True
            # If the sprite color change event is triggered, change the sprite's  color
            elif event.type == SPRITE_COLOR_CHANGE_EVENT:
                sp1.change_color()
                sp2.change_color()
            # If the background color change event is triggered, change the bg color
            elif event.type == BACKGROUND_COLOR_CHANGE_EVENT:
                change_background_color()
            # Update all Sprites
            all_sprite_list.update()
            # Fill the screen with the current bg color 
            screen.fill(bg_color)
            # Draw all sprite to the screen
            all_sprite_list.draw(screen)

            # Refresh the display
            pygame.display.flip()
            # Limit the FPS to 240 
            clock.tick(240)

        # Uninitialize all pygame modules and close the wndow
        pygame.quit()
