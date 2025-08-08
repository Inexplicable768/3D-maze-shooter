import pygame
import math

# Constants
WIDTH, HEIGHT = 800, 600
MAP_SCALE = 64
FOV = math.pi / 3  # 60 degrees
NUM_RAYS = WIDTH
MAX_DEPTH = 800
DELTA_ANGLE = FOV / NUM_RAYS
SCREEN_DIST = WIDTH // (2 * math.tan(FOV / 2))
SCALE = WIDTH // NUM_RAYS

# Simple map
game_map = [
    [1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,1],
    [1,0,1,0,1,0,0,1],
    [1,0,1,0,0,0,0,1],
    [1,0,0,0,1,1,0,1],
    [1,1,1,1,1,1,1,1]
]

cookie_locations = [(80, 80)]

# Player starting position
player_x, player_y = 100, 100
player_angle = 0

# Init
pygame.init()
pygame.display.set_caption("3D Maze thingy")
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

def generate_map(width, height):
    map = [[] for _ in range(height)]
    for i in range(width):
        for j in range(height):
            map[i][j] = 0
            
def cast_rays():
    start_angle = player_angle - FOV / 2 # where the player faces to start
    for ray in range(NUM_RAYS): # go through each ray slice
        current_angle = start_angle + ray * DELTA_ANGLE # the angle we are facing depending on which ray is being cast\
        # trig functions are used to calculate the distance
        sin_a = math.sin(current_angle)
        cos_a = math.cos(current_angle)

        for depth in range(1, MAX_DEPTH):
            # find our coordinates of the rays on the screen using this
            target_x = player_x + depth * cos_a
            target_y = player_y + depth * sin_a

            # how does our ray location match with the thing on the map
            map_x = int(target_x / MAP_SCALE)
            map_y = int(target_y / MAP_SCALE)
            # check if in bounds. if not dont bother
            if 0 <= map_x < len(game_map[0]) and 0 <= map_y < len(game_map):
                # if we have a block draw it then
                if game_map[map_y][map_x] == 1:
                    # Fix fish-eye effect
                    depth *= math.cos(player_angle - current_angle)
                    wall_height = 41000 / (depth + 0.0001) # how high do we want the walls
                    color = 50 / (1 + depth * depth * 0.0001)
                    pygame.draw.rect(screen, (color, color, color),
                                     (ray * SCALE, HEIGHT // 2 - wall_height // 2, SCALE, wall_height))
                    break

def move_player(keys):
    global player_x, player_y, player_angle
    speed = 3
    rot_speed = 0.05

    if keys[pygame.K_a]:
        player_angle -= rot_speed
    if keys[pygame.K_d]:
        player_angle += rot_speed
    if keys[pygame.K_w]:
        dx = math.cos(player_angle) * speed
        dy = math.sin(player_angle) * speed
        if game_map[int((player_y + dy) / MAP_SCALE)][int((player_x + dx) / MAP_SCALE)] == 0:
            player_x += dx
            player_y += dy
    if keys[pygame.K_s]:
        dx = math.cos(player_angle) * speed
        dy = math.sin(player_angle) * speed
        if game_map[int((player_y - dy) / MAP_SCALE)][int((player_x - dx) / MAP_SCALE)] == 0:
            player_x -= dx
            player_y -= dy

# Main loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((100, 100, 100))  # Ceiling color
    pygame.draw.rect(screen, (50, 50, 50), (0, HEIGHT / 2, WIDTH, HEIGHT / 2))  # Floor color 
    keys = pygame.key.get_pressed()
    move_player(keys)
    cast_rays()
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
