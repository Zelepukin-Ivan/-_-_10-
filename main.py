import pygame
import sys
import config
from game_engine import EpidemicSimulation


def draw_ui(screen, is_paused):
    font = pygame.font.SysFont(None, 32)

    restart_rect = pygame.Rect(10, 10, 120, 40)
    pygame.draw.rect(screen, config.GRAY, restart_rect)
    pygame.draw.rect(screen, config.BLACK, restart_rect, 2)
    screen.blit(font.render("Restart", True, config.BLACK), (25, 18))


    pause_rect = pygame.Rect(140, 10, 120, 40)
    pygame.draw.rect(screen, config.GRAY, pause_rect)
    pygame.draw.rect(screen, config.BLACK, pause_rect, 2)
    text = "Start" if is_paused else "Pause"
    screen.blit(font.render(text, True, config.BLACK), (155, 18))


def main():
    pygame.init()
    screen = pygame.display.set_mode((config.WIDTH, config.HEIGHT))
    pygame.display.set_caption("Симуляция эпидемии")
    clock = pygame.time.Clock()

    sim = EpidemicSimulation()
    is_paused = False
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if pygame.Rect(10, 10, 120, 40).collidepoint(event.pos):
                    sim.reset()
                    is_paused = False
                elif pygame.Rect(140, 10, 120, 40).collidepoint(event.pos):
                    is_paused = not is_paused

        if not is_paused:
            sim.update()

        screen.fill(config.WHITE)
        sim.draw(screen)
        draw_ui(screen, is_paused)

        pygame.display.update()
        clock.tick(60)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()