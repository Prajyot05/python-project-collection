# Importing our modules
import pygame
import sys
import random

import pygame.font
from pygame.math import Vector2  # This is done in order to skip writing "pygame.math" everytime.

pygame.init()  # Basically makes all of pygame's functions work.


# Creating the Snake
class SNAKE:
    def __init__(self):
        self.body = [Vector2(5, 10), Vector2(4, 10), Vector2(3, 10)]  # Body of the snake.
        self.direction = Vector2(1, 0)
        self.new_block = False

    def draw_snake(self):
        for block in self.body:
            # Creating a rectangle
            x_pos = block.x * cell_size  # Did this instead of directly writing the equation in block_rect
            y_pos = block.y * cell_size  # So that it becomes cleaner to read.
            block_rect = pygame.Rect(x_pos, y_pos, cell_size, cell_size)

            # Drawing the rectangle.
            pygame.draw.rect(screen, (159, 69, 75), block_rect)

    def move_snake(self):
        if self.new_block is True:
            body_copy = self.body[:]  # Expand
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy[:]
            self.new_block = False
        else:
            body_copy = self.body[: -1]
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy[:]

    def add_block(self):
        self.new_block = True


# Our Snack for the Snake to eat.
class SNACK:
    def __init__(self):
        self.randomize()

    def draw_snack(self):  # Here we draw the snack on the screen.
        snack_rect = pygame.Rect(self.pos.x * cell_size, self.pos.y * cell_size, cell_size, cell_size)
        screen.blit(Apple, snack_rect)
        # pygame.draw.rect(screen, (0, 0, 255), snack_rect)  # Surface, colour, object

    def randomize(self):
        # Creating a x and y position for our SNACK.
        self.x = random.randint(0, cell_number - 1)
        self.y = random.randint(0, cell_number - 1)
        self.pos = Vector2(self.x, self.y)  # We didn't write "pygame.math.vector2" as we imported it


class MAIN:
    def __init__(self):
        self.snake = SNAKE()
        self.snack = SNACK()

    def update(self):
        self.snake.move_snake()
        self.check_collision()
        self.check_fail()

    def draw_elements(self):
        self.draw_grass()
        self.snack.draw_snack()
        self.snake.draw_snake()
        self.draw_score()

    def check_collision(self):
        if self.snack.pos == self.snake.body[0]:  # [0] is the head of the snake
            self.snack.randomize()  # Repositions the snack
            self.snake.add_block()  # Makes the snake longer

    def check_fail(self):
        if not 0 <= self.snake.body[0].x < cell_number or not 0 <= self.snake.body[0].y < cell_number:
            self.game_over()  # Game over if snake moves out of the screen

        for block in self.snake.body[1:]:  # Game over if the snake collides with itself
            if block == self.snake.body[0]:
                self.game_over()

    def game_over(self):
        pygame.quit()
        sys.exit()

    def draw_grass(self):
        grass_color= (67, 209, 61)
        for row in range(cell_number):
            if row % 2 == 0:
                for col in range(cell_number):
                    if col % 2 == 0:
                        grass_rect = pygame.Rect(col * cell_size, row * cell_size, cell_size, cell_size)
                        pygame.draw.rect(screen, grass_color, grass_rect)
            else:
                for col in range(cell_number):
                    if col % 2 != 0:
                        grass_rect = pygame.Rect(col * cell_size, row * cell_size, cell_size, cell_size)
                        pygame.draw.rect(screen, grass_color, grass_rect)

    def draw_score(self):
        score_text = str(len(self.snake.body) - 3)
        score_surface = game_font.render(score_text, True, (56, 74, 12))
        score_x = int(cell_size * cell_number - 60)
        score_y = int(cell_size * cell_number - 40)
        score_rect = score_surface.get_rect(center = (score_x, score_y))
        apple_rect = Apple.get_rect(midright = (score_rect.left, score_rect.centery))

        screen.blit(score_surface, score_rect)
        screen.blit(Apple, apple_rect)


# Creates  the game window.
cell_size = 32
cell_number = 20
screen = pygame.display.set_mode((cell_number * cell_size, cell_number * cell_size))
clock = pygame.time.Clock()  # Every computer has different speeds, so set a speed for our game.
Apple = pygame.image.load('C:/Users/Mohan/PycharmProjects/Snake2/Final Apple Pic.png').convert_alpha()
Apple = pygame.transform.scale(Apple, (30, 30))
game_font = pygame.font.Font('C:/Users/Mohan/PycharmProjects/Snake2/sunshine_formula/sunshineformulaDEMO.otf', 25)

SCREEN_UPDATE = pygame.USEREVENT
pygame.time.set_timer(SCREEN_UPDATE, 200)

main_game = MAIN()

# Main game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()  # pretty much is the reverse of pygame.init
            sys.exit()  # Exits all code, unlike line 12 which only closes pygame

        if event.type == SCREEN_UPDATE:
            main_game.update()

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP:
                if main_game.snake.direction.y != 1:
                    main_game.snake.direction = Vector2(0, -1)
            if event.key == pygame.K_DOWN:
                if main_game.snake.direction.y != -1:
                    main_game.snake.direction = Vector2(0, 1)
            if event.key == pygame.K_RIGHT:
                if main_game.snake.direction.x != -1:
                    main_game.snake.direction = Vector2(1, 0)
            if event.key == pygame.K_LEFT:
                if main_game.snake.direction.x != 1:
                    main_game.snake.direction = Vector2(-1, 0)

    screen.fill((0, 255, 0))
    main_game.draw_elements()
    pygame.display.update()
    clock.tick(40)
