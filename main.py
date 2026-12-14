
import pygame
import sys

from game.scenes.battle_scene import BattleScene

pygame.init()

WIDTH = 1000
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Lovebound")

clock = pygame.time.Clock()

battle_scene = BattleScene(screen)

running = True
in_battle = False

while running:

    dt = clock.tick(60) / 1000

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                if in_battle:
                    in_battle = False
                else:
                    running = False

            if event.key == pygame.K_SPACE:
                in_battle = True

        if in_battle:
            battle_scene.handle_event(event)

    if in_battle:
        battle_scene.update(dt)
        battle_scene.draw()
    else:
        screen.fill((30, 30, 45))

        font = pygame.font.Font(None, 64)
        text = font.render("LOVEBOUND", True, (255, 255, 255))

        screen.blit(
            text,
            (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2)
        )

    pygame.display.flip()

pygame.quit()
sys.exit()
