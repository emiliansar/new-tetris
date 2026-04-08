import pygame as pg

# from classes.units.base.class_Figure import Figure
from classes.units.custom.class_YandexIcon import YandexIcon
from classes.units.custom.class_Delete import Delete
from classes.units.base.class_UnitFigure import UnitFigure

from units.units import icons, colors

class Battlefield:
    def __init__(
        self,
        screen,
    ):
        self.scr = screen
        self.width = screen.get_width()
        self.height = screen.get_height()
        self.is_game_over = False

        self.cell_size = 128
        self.cols = 8
        self.rows = 8

        self.field_width = self.cell_size * self.cols
        self.field_height = self.cell_size * self.rows

        self.field_x = (self.width - self.field_width) // 2
        self.field_y = self.height - self.field_height - 50

        self.border_width = 10

        self.grid = [
            ['0', '0', '0', '0', '0', '0', '0', '0',],
            ['0', '0', '0', '0', '0', '0', '0', '0',],
            ['0', '0', '0', '0', '0', '0', '0', '0',],
            ['0', '0', '0', '0', '0', '0', '0', '0',],
            ['0', '0', '0', '0', '0', '0', '0', '0',],
            ['0', '0', '0', '0', '0', '0', '0', '0',],
            ['0', '0', '0', '0', '0', '0', '0', '0',],
            ['0', '0', '0', '0', '0', '0', '0', '0',]
        ]

        # self.yandex_icon = YandexIcon(
        #     self.scr,
        #     self.cell_size,
        #     fail_speed=60
        # )

        # self.delete = Delete(
        #     self.scr,
        #     self.cell_size,
        #     self.grid,
        #     fail_speed=60
        # )
        self.unit_figure = UnitFigure(
            self.scr,
            self.grid,
            self.cell_size,
            self.field_x,
            self.field_y
        )


    def handle_event(self, event):
        self.unit_figure.handle_event(event)

    def move(self):
        if self.is_game_over:
            return

        self.apply_gravity_to_baked_cells()

        self.unit_figure.move()

        if self.unit_figure.is_baked:
            self.apply_gravity_to_baked_cells()

            self.unit_figure = UnitFigure(
                self.scr,
                self.grid,
                self.cell_size,
                self.field_x,
                self.field_y
            )

            if self.unit_figure.is_game_over:
                self.is_game_over = True

    def draw(self):
        self.scr.fill((0, 0, 0))
        self._draw_walls()
        self._draw_grid()

        self.unit_figure.draw()

    def _draw_walls(self):
        color = (255, 255, 255)  # белый цвет стенок
        w = self.border_width
        x = self.field_x
        y = self.field_y
        fw = self.field_width
        fh = self.field_height

        pg.draw.rect(
            self.scr,
            color,
            (x - w, y, w, fh)
        )

        pg.draw.rect(
            self.scr,
            color,
            (x + fw, y, w, fh)
        )

        pg.draw.rect(
            self.scr,
            color,
            (x - w, y + fh, fw + w * 2, w)
        )

    def _draw_grid(self):
        for row_index, row in enumerate(self.grid):
            for col_index, cell in enumerate(row):
                if cell == '0' or cell == 'X':
                    continue

                if isinstance(cell, dict):
                    if cell.get('healed'):
                        continue

                    unit_type = cell['unit_type']
                    icon_name = cell['icon_name']

                    icon_path = f"images/{icons[unit_type][icon_name]}"
                    image = pg.image.load(icon_path).convert_alpha()
                    image = pg.transform.smoothscale(image, (self.cell_size, self.cell_size))

                    overlay = pg.Surface((self.cell_size, self.cell_size), pg.SRCALPHA)

                    base_color = colors[unit_type]

                    if cell.get('healed'):
                        # Залеченные - ярко-зелёная подсветка
                        overlay.fill((0, 255, 0, 100))
                    elif cell.get('infected'):
                        # Заражённые - фиолетовая подсветка
                        overlay.fill((128, 0, 128, 100))
                    elif cell.get('damaged'):
                        # Повреждённые - тёмно-красная подсветка
                        overlay.fill((100, 0, 0, 100))
                    elif cell.get('blocked'):
                        # Заблокированные - серая подсветка
                        overlay.fill((100, 100, 100, 100))
                    else:
                        overlay.fill(base_color)

                    x = self.field_x + col_index * self.cell_size
                    y = self.field_y + row_index * self.cell_size

                    self.scr.blit(overlay, (x, y))
                    self.scr.blit(image, (x, y))
                    pg.draw.rect(self.scr, colors[unit_type], (x, y, self.cell_size, self.cell_size), 2)

    def apply_gravity_to_baked_cells(self):
        moved = 0
        changed = True
        while changed:
            changed = False
            for row_index in range(self.rows - 2, -1, -1):
                for col_index in range(self.cols):
                    cell = self.grid[row_index][col_index]
                    if isinstance(cell, dict) and cell.get('state') == 'baked':
                        below = self.grid[row_index + 1][col_index]
                        if below == '0':
                            self.grid[row_index + 1][col_index] = cell
                            self.grid[row_index][col_index] = '0'
                            changed = True
                            moved += 1
        if moved > 0:
            print(f"Gravity: moved {moved} cells")

    def get_cleared_count(self):
        return self.unit_figure.get_cleared_count()

    def reset_cleared_count(self):
        self.unit_figure.reset_cleared_count()