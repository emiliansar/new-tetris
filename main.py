import pygame as pg
from pygame.display import set_mode, set_caption
from pygame.locals import QUIT

from classes.class_Game import Game


pg.init()

size = [1920, 1080]
scr = set_mode(size)
set_caption("Новый тетрис")
clock = pg.time.Clock()
fps = 60

game = Game(scr)

while True:

    for event in pg.event.get():
        if event.type == QUIT:
            pg.quit()
            exit()
        if event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
            pg.quit()
            exit()

        game.handle_event(event)

    game.move()
    game.draw()

    pg.display.update()
    clock.tick(fps)

pg.quit()