import pygame
import sys

# --- Configuración ---
WIDTH = 800
HEIGHT = 600
FPS = 60
BACKGROUND = (20, 20, 20)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini p5 con pygame")
clock = pygame.time.Clock()

# --- Variables globales ---
frame_count = 0


# --- Setup (se ejecuta una vez) ---
def setup():
    pass


# --- Draw (se ejecuta cada frame) ---
def draw():
    pass


# --- Loop principal ---
def main():
    setup()
    running = True

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        draw()
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()