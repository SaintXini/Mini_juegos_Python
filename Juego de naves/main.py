import sys

import pygame

def run_game():
    ## funciona para iniciar el juego y crear la pantalla
    pygame.init()
    # Aca creamos para poder visualizar la pantalla
    window = pygame.display.set_mode((800, 600))
    # titulo del juegos
    pygame.display.set_caption("Invasión Alienigena")

    # inicializa el bucle principal
    while True:
        # cualquier evento de teclado o de ratón hara que se active este bucle
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

    # En este ciclo declarafemos funciones if para poder responder a eventos
  
        # esto hace que muestre la nueva pantalla visible
        pygame.display.flip()

run_game()