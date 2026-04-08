import pygame as pg

from pygame.image import load
from pygame.transform import scale_by
from random import uniform

from classes.units.base.class_GoodUnit import GoodUnit

class Delete(GoodUnit):
    def __init__(self, screen, step, grid, fail_speed=30):
        super().__init__(screen, step, grid, fail_speed)
        self.name = 'Delete'

        self.image = scale_by(load('images/Delete.svg').convert_alpha(), 0.5)
        self.generator()