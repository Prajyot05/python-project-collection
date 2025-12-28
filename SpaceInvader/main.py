#                ------------- SPACE INVADERS -------------

import pygame
import random
import math
from pygame import mixer

# This is done to initialize pygame, or it won't work.
pygame.init()

# Makes a window
screen = pygame.display.set_mode((800, 600))
running = True

# Tile(Caption) and Icon
pygame.display.set_caption("Space Invaders")
icon = pygame.image.load("ufo.png")
pygame.display.set_icon(icon)

# Adding Player's Spaceship
playerImg = pygame.image.load("spaceship.png")
# Transforms our image into 64 by 64 pixel size.
playerImg = pygame.transform.scale(playerImg, (64, 64))
# Spaceship's starting coordinates.
playerX = 370
playerY = 500
# We don't want to change original X value so we create a new variable.
playerX_change = 0

# Adding Enemy(Same as adding the player)
# These first few lines turn the variables into a list.
enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemies = 6
for i in range(num_of_enemies):
    enemyImg.append(pygame.image.load("enemy.png"))
    enemyX.append(random.randint(0, 736))
    enemyY.append(random.randint(0, 50))
    enemyX_change.append(0.3)
    enemyY_change.append(0.04)

# Adding bullet, also similar to adding the previous two.
bulletImg = pygame.image.load("bullet.png")
bulletImg = pygame.transform.scale(bulletImg, (40, 40))
bulletX = 0
bulletY = 480
bulletX_change = 0  # Useless but just for the sake of uniformity.
bulletY_change = 2
bullet_state = "ready"  # So you can't see it on the screen at the beginning.

# Adding the background image and sounds and resizing it.
backgroundImg = pygame.image.load("background.jpg")
backgroundImg = pygame.transform.scale(backgroundImg, (800, 600))
mixer.music.load("backgroundMusic.mp3")
mixer.music.play(-1)

# Score and its Font.
score_value = 0
font = pygame.font.Font('freesansbold.ttf', 40)
textX = 10
textY = 10


def show_score(x, y):
    score = font.render("Score: " + str(score_value), True, (0, 204, 0))
    screen.blit(score, (x, y))


# Game Over
def game_over_text():
    over_font = pygame.font.Font('freesansbold.ttf', 80)
    over_font = over_font.render("GAME OVER", True, (255, 0, 0))
    screen.blit(over_font, (160, 250))


# Screen.blit draws the image on the screen of the game.
def player(x, y):
    screen.blit(playerImg, (x, y))


def enemy(x, y, i):
    screen.blit(enemyImg[i], (x, y))


def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletImg, (x + 13, y + 10))


def collision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt((math.pow(enemyX - bulletX, 2)) + (math.pow(enemyY - bulletY, 2)))
    if distance < 27:
        return True
    else:
        return False


# Keeps the game running until "running" turns false.
while running:
    # Those three 0s stand for RGB: red, green, blue so all 0 makes black color.
    screen.fill((0, 0, 0))
    # Making the background image stay as long as 'running' = True.
    screen.blit(backgroundImg, (0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # I made a mistake here over a hundred times, it's event.type not .key
            running = False

        # When keys are pressed, check for directions(Right or left).
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -0.3
            if event.key == pygame.K_RIGHT:
                playerX_change = 0.3
            if event.key == pygame.K_SPACE:
                if bullet_state == "ready":
                    bullet_sound = mixer.Sound("shooting.mp3")
                    bullet_sound.play()
                    bulletX = playerX
                    fire_bullet(bulletX, bulletY)

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                playerX_change = 0

    # Changing x coordinate of the spaceship.
    playerX += playerX_change
    # Creating Boundaries so that spaceship doesn't go past these coordinates.
    if playerX <= 0:
        playerX = 0
    elif playerX >= 736:
        playerX = 736

    # Creating boundaries so enemies change direction after hitting extremes.
    for i in range(num_of_enemies):
        # Game Over : When enemy reaches a particular point, you lose.
        if enemyY[i] > 480:
            for j in range(num_of_enemies):
                enemyY[j] = 2000  # Done just to remove it from the screen.

            game_over_text()
            mixer.music.stop()
            break
        enemyX[i] += enemyX_change[i]
        if enemyX[i] <= 0:
            enemyX_change[i] = 0.3
        elif enemyX[i] >= 736:
            enemyX_change[i] = -0.3
        # Moving the enemies changing their coordinates.
        enemyY[i] += enemyY_change[i]

        # Collision
        colliding = collision(enemyX[i], enemyY[i], bulletX, bulletY)
        if colliding:
            collision_sound = mixer.Sound("explosion.mp3")
            collision_sound.play()
            bulletY = 480
            bullet_state = "ready"
            score_value += 1
            enemyX[i] = random.randint(0, 736)
            enemyY[i] = random.randint(0, 50)
        enemy(enemyX[i], enemyY[i], i)

    # Bullet movement.
    if bulletY <= 0:
        bulletY = 480
        bullet_state = "ready"

    if bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_change

    # Calling the function "player" and "show_score" and intro.
    player(playerX, playerY)
    show_score(textX, textY)
    # This needs to be added everytime you change the display
    pygame.display.update()
