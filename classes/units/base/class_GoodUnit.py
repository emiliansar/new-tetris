import pygame as pg

from .class_Figure import Figure

class GoodUnit(Figure):
    def __init__(self, screen, step, grid, fail_speed=30):
        super().__init__(screen, step, grid, fail_speed)
        self.type = 'good'
        self.image = pg.Surface((self.cell_size, self.cell_size), pg.SRCALPHA)

        self.image.fill((0, 100, 0, 25))