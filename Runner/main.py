# I've pretty much completed this but idk how to get rid of that extra character
import random
import sys
import pygame
from random import randint

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('walk1.png').convert_alpha()
        self.rect = self.image.get_rect(midbottom = (200, 300))
        self.gravity = 0

    def player_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] and self.rect.bottom >= 30:
            self.gravity = -20

    def apply_gravity(self):
        self.gravity += 1
        self.rect.y += self.gravity
        if self.rect.bottom >= 300:
            self.rect.bottom = 300

    def update(self):
        self.player_input()
        self.apply_gravity()

def display_score():
    current_time = (pygame.time.get_ticks() - start_time) // 1000
    score_surf = text_font.render(f'Score : {current_time}', False, (64, 64, 64))
    score_rect = score_surf.get_rect(center = (400, 50))
    screen.blit(score_surf, score_rect)
    return current_time


def obstacle_movement(obstacle_list):
    if obstacle_list:
        for obstacle_rect in obstacle_list:
            obstacle_rect.x -= 5

            if obstacle_rect.bottom == 300:
                screen.blit(snail_surf, obstacle_rect)
            else:
                screen.blit(fly_surf, obstacle_rect)

        obstacle_list = [obstacle for obstacle in obstacle_list if obstacle.x > -100]
        return obstacle_list
    else:
        return []


def collision(player, obstacles):
    if obstacles:
        for obstacle_rect in obstacles:
            if player.colliderect(obstacle_rect):
                return False
    return True

def player_animation():
    global player_surf, player_index
    if player_rect.bottom < 300:
        player_surf = player_jump
    else:
        player_index += 0.1
        if player_index >= len(player_walk):
            player_index = 0
        player_surf = player_walk[int(player_index)]

pygame.init()  # Initializing
screen = pygame.display.set_mode((800, 400))
pygame.display.set_caption('Runner')
clock = pygame.time.Clock()
# text_font = pygame.font.Font('C:/Users/Mohan/PycharmProjects/Runner/Pixeltype.ttf', 50)
text_font = pygame.font.Font('Pixeltype.ttf', 50)
game_active = True
start_time = 0
score = 0

player = pygame.sprite.GroupSingle()
player.add(Player())

# sky_surface = pygame.image.load('C:/Users/Mohan/PycharmProjects/Runner/sky.png')
sky_surface = pygame.image.load('sky.png')
ground_surface = pygame.image.load('ground.png')

# score_surface = text_font.render('Runner', False, (64, 64, 64))  # RGB Color system
# score_rect = score_surface.get_rect(center = (400, 50))

# Obstacles
snail_frame1 = pygame.image.load('snail1.png').convert_alpha()
snail_frame2 = pygame.image.load('snail2.png').convert_alpha()
snail_frames = [snail_frame1, snail_frame2]
snail_frame_index = 0
snail_surf = snail_frames[snail_frame_index]

fly_frame1 = pygame.image.load('Fly1.png').convert_alpha()
fly_frame2 = pygame.image.load('Fly2.png').convert_alpha()
fly_frames = [fly_frame1, fly_frame2]
fly_frame_index = 0
fly_surf = fly_frames[fly_frame_index]

obstacle_rect_list = []

player_walk1 = pygame.image.load('walk1.png').convert_alpha()
player_walk2 = pygame.image.load('walk2.png').convert_alpha()
player_walk = [player_walk1, player_walk2]
player_index = 0
player_jump = pygame.image.load('jump.png').convert_alpha()

player_surf = player_walk[player_index]
player_rect = player_surf.get_rect(midbottom = (80, 300))
player_gravity = 0

player_stand = pygame.image.load('stand.png').convert_alpha()
player_stand = pygame.transform.scale2x(player_stand)
player_stand_rect = player_stand.get_rect(center = (400, 200))

game_name = text_font.render('Pixel  Runner', False, (160, 60, 60))
game_name_rect = game_name.get_rect(center=(400, 80) )

game_message = text_font.render('Press space to run', False, (100, 16, 120))
game_message_rect = game_message.get_rect(center = (400, 320))

# Timers
obstacle_timer = pygame.USEREVENT + 1  # Do +1 to avoid any confusion with ready-made material
pygame.time.set_timer(obstacle_timer, 1500)

snail_animation_timer = pygame.USEREVENT + 2
pygame.time.set_timer(snail_animation_timer, 500)

fly_animation_timer = pygame.USEREVENT + 2
pygame.time.set_timer(fly_animation_timer, 200)

while True:  # Here we draw everything and update all elements
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()  # Opposite of pygame.init()
            sys.exit()

        if game_active:
            if player_rect.bottom == 300:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        player_gravity = -20

            if player_rect.bottom == 300:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if player_rect.collidepoint(event.pos):  # If mouse in on player and clicks, jump
                        player_gravity = -20

        else:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    game_active = True
                    start_time = pygame.time.get_ticks()

        if game_active:
            if event.type == obstacle_timer:
                if randint(0, 2):
                    obstacle_rect_list.append(snail_surf.get_rect(bottomright = (randint(900, 1100), 300)))
                else:
                    obstacle_rect_list.append(fly_surf.get_rect(bottomright = (randint(900, 1100), 210)))

            if event.type == snail_animation_timer:
                if snail_frame_index == 0:
                    snail_frame_index = 1
                else:
                    snail_frame_index = 0
                snail_surf = snail_frames[snail_frame_index]

            if event.type == fly_animation_timer:
                if fly_frame_index == 0:
                    fly_frame_index = 1
                else:
                    fly_frame_index = 0
                fly_surf = fly_frames[fly_frame_index]



    if game_active:
        screen.blit(sky_surface, (0, 0))  # BLIT = Block Image Transfer(to put one surface on another surface)
        screen.blit(ground_surface, (0, 300))
        score = display_score()

        # Player
        player_gravity += 1
        player_rect.y += player_gravity
        if player_rect.bottom >= 300:  # Solidifying the ground
            player_rect.bottom = 300
        player_animation()
        screen.blit(player_surf, player_rect)
        player.draw(screen)
        player.update()

        # Obstacle Movement
        obstacle_rec_list = obstacle_movement(obstacle_rect_list)

        # Collision
        game_active = collision(player_rect, obstacle_rec_list)

    else:
        screen.fill((94, 129, 162))
        screen.blit(player_stand, player_stand_rect)
        obstacle_rect_list.clear()
        player_rect.midbottom = (80, 300)
        player_gravity = 0

        score_message = text_font.render(f'Your Score: {score}', False, (111, 196, 169))
        score_message_rect = score_message.get_rect(center=(400, 330))
        screen.blit(game_name, game_name_rect)

        if score == 0:
            screen.blit(game_message, game_message_rect)
        else:
            screen.blit(score_message, score_message_rect)


#    keys = pygame.key.get_pressed()
#    if keys[pygame.K_SPACE]:
#        print('Jumped')

    pygame.display.update()
    clock.tick(40)
