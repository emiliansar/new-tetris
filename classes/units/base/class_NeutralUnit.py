import pygame as pg

from .class_Figure import Figure

class NeutralUnit(Figure):
    def __init__(self, screen, step, fail_speed=30):
        super().__init__(screen, step, fail_speed)
        self.type = 'neutral'
        self.image = pg.Surface((self.cell_size, self.cell_size), pg.SRCALPHA)
        self.image.fill((128, 128, 128, 100))

        self.generator()