import pygame
from functions import draw_text
from assets import *

def main():
    pygame.init()
    screen = pygame.display.set_mode((1200, 600))
    pygame.display.set_caption("1337 haxor")

    #colors
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)

    rect = pygame.Rect(50, 50, 500, 300)

    font = pygame.font.SysFont('dejavusansmono', 24) # None uses the default font, 36 is the font size
    text = "Summoning Familiar Daemon... success! Familiar 'Bytefang' now guarding the stack."
    #text = font.render("Summoning Familiar Daemon... success! Familiar 'Bytefang' now guarding the stack.", True, WHITE)  # True enables anti-aliasing
    print(pygame.font.get_fonts())

    # Main loop
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False


        screen.fill(BLACK)

        y = 130
        for line in dragon.splitlines():
            dragon_line = font.render(line, True, WHITE)
            screen.blit(dragon_line, (150, y))
            y += 24

        #draw_text(screen, text, font, WHITE, rect)

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()