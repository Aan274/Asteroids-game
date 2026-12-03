import pygame
from logger import log_state
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    try :
        while True :
            log_state()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return

            updatable = pygame.sprite.Group()
            drawable = pygame.sprite.Group()

            Player.containers = (updatable, drawable)
            player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

            updatable.update(dt)

            screen.fill("black")

            for sprite in drawable:
                sprite.draw(screen)

            pygame.display.flip()

            dt = clock.tick(60) / 1000


    finally:
        pygame.quit()


if __name__ == "__main__":
    main()

