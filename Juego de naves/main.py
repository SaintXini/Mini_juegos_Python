import sys

import pygame

from conf import Configuraciones

def run_game():
    ## funciona para iniciar el juego y crear la pantalla
    pygame.init()
    ai_conf = Configuraciones()
    # Aca creamos para poder visualizar la pantalla
    window = pygame.display.set_mode((ai_conf.screen_width, ai_conf.screen_height))
    pygame.display.set_caption("Invasión Alienigena")

    # inicializa el bucle principal
    while True:
        # cualquier evento de teclado o de ratón hara que se active este bucle
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

        # 
        window.fill(ai_conf.bg_color)
        # esto hace que muestre la nueva pantalla visible
        pygame.display.flip()

run_game()