"""Endless Runner: game Pygame satu layar tanpa aset eksternal."""

import pygame
import random

WIDTH, HEIGHT = 900, 500
GROUND_Y = 390
SKY = (17, 24, 48)
NEON = (75, 235, 190)
WHITE = (240, 247, 255)


class Runner:
    """Pemain sederhana dengan lompatan dan gravitasi."""

    def __init__(self):
        self.rect = pygame.Rect(115, GROUND_Y - 54, 42, 54)
        self.velocity_y = 0.0
        self.on_ground = True

    def jump(self):
        if self.on_ground:
            self.velocity_y = -690
            self.on_ground = False

    def update(self, dt):
        self.velocity_y += 1800 * dt
        self.rect.y += int(self.velocity_y * dt)
        if self.rect.bottom >= GROUND_Y:
            self.rect.bottom = GROUND_Y
            self.velocity_y = 0
            self.on_ground = True

    def draw(self, surface):
        pygame.draw.rect(surface, NEON, self.rect, border_radius=8)
        pygame.draw.rect(surface, WHITE, (self.rect.x + 23, self.rect.y + 11, 10, 10), border_radius=3)
        pygame.draw.rect(surface, (9, 15, 30), (self.rect.x + 27, self.rect.y + 14, 4, 4), border_radius=2)


class Obstacle:
    """Rintangan kotak yang bergerak dari kanan ke kiri."""

    def __init__(self):
        height = random.choice((34, 48, 60))
        width = random.choice((28, 36))
        self.rect = pygame.Rect(WIDTH + 20, GROUND_Y - height, width, height)

    def update(self, speed, dt):
        self.rect.x -= int(speed * dt)

    def draw(self, surface):
        pygame.draw.rect(surface, (255, 105, 125), self.rect, border_radius=6)
        pygame.draw.rect(surface, (255, 191, 199), (self.rect.x + 5, self.rect.y + 7, 5, 5), border_radius=2)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Neon Runner | Pygame")
    clock = pygame.time.Clock()
    player = Runner()
    obstacles = []
    spawn_event = pygame.USEREVENT + 1
    pygame.time.set_timer(spawn_event, 1450)
    game_over = False
    running = True

    while running:
        dt = min(clock.tick(60) / 1000, 0.05)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                if not game_over:
                    player.jump()
            elif event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                player.jump()
            elif event.type == spawn_event and not game_over:
                obstacles.append(Obstacle())

        if not game_over:
            player.update(dt)
            for obstacle in obstacles:
                obstacle.update(330, dt)
                if player.rect.colliderect(obstacle.rect):
                    game_over = True
            obstacles = [obstacle for obstacle in obstacles if obstacle.rect.right > 0]
        screen.fill(SKY)
        pygame.draw.circle(screen, (255, 211, 112), (740, 100), 36)
        pygame.draw.rect(screen, (34, 48, 77), (0, GROUND_Y, WIDTH, HEIGHT - GROUND_Y))
        pygame.draw.line(screen, NEON, (0, GROUND_Y), (WIDTH, GROUND_Y), 3)
        for obstacle in obstacles:
            obstacle.draw(screen)
        player.draw(screen)
        if game_over:
            font = pygame.font.Font(None, 64)
            label = font.render("GAME OVER", True, WHITE)
            screen.blit(label, label.get_rect(center=(WIDTH // 2, HEIGHT // 2)))
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
