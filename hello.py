import sys
import random
import pygame

# Simple Pong game using pygame.

WIDTH = 800
HEIGHT = 480
FPS = 60

PADDLE_W = 12
PADDLE_H = 80
PADDLE_SPEED = 6

BALL_SIZE = 12
BALL_SPEED = 5
BALL_SPEED_MAX = 9

SCORE_TO_WIN = 7

BG_COLOR = (20, 22, 28)
FG_COLOR = (230, 230, 235)
ACCENT = (80, 180, 255)


def clamp(value, low, high):
    return max(low, min(high, value))


def reset_ball(direction):
    vx = BALL_SPEED * direction
    vy = random.choice([-3, -2, 2, 3])
    return pygame.Rect(WIDTH // 2 - BALL_SIZE // 2, HEIGHT // 2 - BALL_SIZE // 2, BALL_SIZE, BALL_SIZE), [vx, vy]


def draw_center_line(screen):
    dash_h = 12
    gap = 10
    y = 0
    while y < HEIGHT:
        pygame.draw.rect(screen, FG_COLOR, (WIDTH // 2 - 2, y, 4, dash_h))
        y += dash_h + gap


def main():
    pygame.init()
    pygame.display.set_caption("Pong")
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 28)
    big_font = pygame.font.SysFont("Arial", 48)

    left = pygame.Rect(30, HEIGHT // 2 - PADDLE_H // 2, PADDLE_W, PADDLE_H)
    right = pygame.Rect(WIDTH - 30 - PADDLE_W, HEIGHT // 2 - PADDLE_H // 2, PADDLE_W, PADDLE_H)

    ball, ball_vel = reset_ball(direction=random.choice([-1, 1]))

    left_score = 0
    right_score = 0

    paused = False
    serve_direction = random.choice([-1, 1])

    while True:
        dt = clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit(0)
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit(0)
                if event.key == pygame.K_SPACE and (left_score >= SCORE_TO_WIN or right_score >= SCORE_TO_WIN):
                    left_score = 0
                    right_score = 0
                    left.y = HEIGHT // 2 - PADDLE_H // 2
                    right.y = HEIGHT // 2 - PADDLE_H // 2
                    ball, ball_vel = reset_ball(direction=random.choice([-1, 1]))
                    paused = False
                if event.key == pygame.K_SPACE and paused:
                    paused = False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            left.y -= PADDLE_SPEED
        if keys[pygame.K_s]:
            left.y += PADDLE_SPEED
        if keys[pygame.K_UP]:
            right.y -= PADDLE_SPEED
        if keys[pygame.K_DOWN]:
            right.y += PADDLE_SPEED

        left.y = clamp(left.y, 0, HEIGHT - PADDLE_H)
        right.y = clamp(right.y, 0, HEIGHT - PADDLE_H)

        if not paused and left_score < SCORE_TO_WIN and right_score < SCORE_TO_WIN:
            ball.x += ball_vel[0]
            ball.y += ball_vel[1]

            if ball.top <= 0 or ball.bottom >= HEIGHT:
                ball_vel[1] *= -1

            if ball.colliderect(left) and ball_vel[0] < 0:
                ball.left = left.right
                ball_vel[0] *= -1
                offset = (ball.centery - left.centery) / (PADDLE_H / 2)
                ball_vel[1] = clamp(int(offset * BALL_SPEED_MAX), -BALL_SPEED_MAX, BALL_SPEED_MAX)

            if ball.colliderect(right) and ball_vel[0] > 0:
                ball.right = right.left
                ball_vel[0] *= -1
                offset = (ball.centery - right.centery) / (PADDLE_H / 2)
                ball_vel[1] = clamp(int(offset * BALL_SPEED_MAX), -BALL_SPEED_MAX, BALL_SPEED_MAX)

            if ball.right < 0:
                right_score += 1
                serve_direction = 1
                ball, ball_vel = reset_ball(direction=serve_direction)
                paused = True

            if ball.left > WIDTH:
                left_score += 1
                serve_direction = -1
                ball, ball_vel = reset_ball(direction=serve_direction)
                paused = True

        screen.fill(BG_COLOR)
        draw_center_line(screen)
        pygame.draw.rect(screen, FG_COLOR, left)
        pygame.draw.rect(screen, FG_COLOR, right)
        pygame.draw.rect(screen, ACCENT, ball)

        score_text = font.render(f"{left_score}   {right_score}", True, FG_COLOR)
        screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 20))

        if paused and left_score < SCORE_TO_WIN and right_score < SCORE_TO_WIN:
            hint = font.render("Press SPACE to serve", True, FG_COLOR)
            screen.blit(hint, (WIDTH // 2 - hint.get_width() // 2, HEIGHT - 50))

        if left_score >= SCORE_TO_WIN or right_score >= SCORE_TO_WIN:
            winner = "Left Player" if left_score > right_score else "Right Player"
            win_text = big_font.render(f"{winner} wins!", True, FG_COLOR)
            hint = font.render("Press SPACE to restart", True, FG_COLOR)
            screen.blit(win_text, (WIDTH // 2 - win_text.get_width() // 2, HEIGHT // 2 - 40))
            screen.blit(hint, (WIDTH // 2 - hint.get_width() // 2, HEIGHT // 2 + 10))

        pygame.display.flip()


if __name__ == "__main__":
    main()
