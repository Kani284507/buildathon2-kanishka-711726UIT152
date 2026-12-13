
import pygame
import random

# Initialize pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball")

clock = pygame.time.Clock()

# Paddle settings
paddle = pygame.Rect(350, 550, 100, 20)
paddle_speed = 8

# Ball settings
ball = pygame.Rect(random.randint(0, WIDTH - 30), 0, 30, 30)
ball_speed = 5

# Score and missed count
score = 0
missed = 0

# Font
font = pygame.font.SysFont(None, 40)

# Main game loop
running = True

while running:

    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # UPDATE PADDLE
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        paddle.x -= paddle_speed

    if keys[pygame.K_RIGHT]:
        paddle.x += paddle_speed

    # Keep paddle inside screen
    paddle.clamp_ip(screen.get_rect())

    # UPDATE BALL
    ball.y += ball_speed

    # Check collision
    if paddle.colliderect(ball):
        score += 1
        ball.topleft = (random.randint(0, WIDTH - 30), 0)

    # Check if ball is missed
    if ball.top > HEIGHT:
        missed += 1
        ball.topleft = (random.randint(0, WIDTH - 30), 0)

    # DRAW
    screen.fill((20, 20, 35))

    # Draw paddle
    pygame.draw.rect(
        screen, (0, 200, 255), paddle, border_radius=6
    )

    # Draw ball
    pygame.draw.ellipse(screen, (255, 200, 0), ball)

    # Display score
    text = font.render(
        f"Score: {score}   Missed: {missed}",
        True,
        (255, 255, 255)
    )

    screen.blit(text, (10, 10))

    # Update display
    pygame.display.flip()

    clock.tick(60)

# Quit pygame
pygame.quit()
