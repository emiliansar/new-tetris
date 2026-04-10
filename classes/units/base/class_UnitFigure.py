import pygame as pg

from pygame.locals import QUIT, K_ESCAPE, KEYDOWN, RESIZABLE, FULLSCREEN, K_UP, K_LEFT, K_RIGHT, K_DOWN
from pygame.key import get_pressed

from pygame.image import load
from pygame.transform import scale_by
from random import choice, uniform, choices

from units.units import icons, figures, colors, type_weights, abilities

class UnitFigure:
    def __init__(self, screen, grid, cell_size, field_x, field_y, level=1, audio_manager=None):
        self.scr = screen
        self.cell_size = cell_size
        self.field_x = field_x
        self.field_y = field_y
        self.grid = grid
        self.level = level  # Сначала устанавливаем level!
        
        self.generate_unit()
        
        self.grid_row = 0
        self.grid_col = (len(self.grid[0]) - len(self.unit[0])) // 2

        self.cleared_cells = 0
        self.bad_destroyed = 0  # Счётчик уничтоженных вирусов
        self.frame_counter = 0
        self.fail_speed = 30
        self.is_baked = False
        self.is_game_over = False
        self.is_clicked = {
            'left': False,
            'right': False,
            'bottom': False,
        }
        self.audio_manager = audio_manager

        if self.can_place_unit(self.unit, self.grid_row, self.grid_col):
            self.place_in_grid()
        else:
            self.is_game_over = True

    def generate_unit(self):
        # Простые фигуры (уровень 1)
        simple_figures = ['one_cell']
        # Все фигуры (уровень 2)
        all_figures = list(figures.keys())
        
        if self.level == 1:
            self.unit = figures[choice(simple_figures)]
        else:
            self.unit = figures[choice(all_figures)]
        
        # Простые иконки (уровень 1): delete, brick, yandex, wot, wow
        simple_icons = ['delete', 'brick', 'yandex', 'wot', 'wow']
        # Все иконки (уровень 2)
        all_icons_good = list(icons['good'].keys())
        all_icons_bad = list(icons['bad'].keys())
        all_icons_neutral = list(icons['neutral'].keys())
        
        if self.level == 1:
            all_icons = simple_icons
        else:
            all_icons = all_icons_good + all_icons_bad + all_icons_neutral
        
        self.icon_name = choice(all_icons)
        
        # Определяем тип по иконке
        for utype, icons_dict in icons.items():
            if self.icon_name in icons_dict:
                self.unit_type = utype
                break
        
        self.icon_path = f'images/{icons[self.unit_type][self.icon_name]}'
        self.color = colors[self.unit_type]

        self.image = load(self.icon_path).convert_alpha()
        self.image = pg.transform.smoothscale(self.image, (self.cell_size, self.cell_size))

        self.overlay = pg.Surface((self.cell_size, self.cell_size), pg.SRCALPHA)
        self.overlay.fill(self.color)

        self.effect = abilities[self.icon_name]

        if self.effect == 'armor':
            self.hp = 5
            self.max_hp = 5

    def calculate_type_weights(self):
        good_count = 0
        bad_count = 0

        for row in self.grid:
            for cell in row:
                if isinstance(cell, dict):
                    if cell.get('unit_type') == 'good':
                        good_count += 1
                    elif cell.get('unit_type') == 'bad':
                        bad_count += 1

        total = good_count + bad_count

        if total == 0:
            # На старте даём преимущество good
            return {'good': 60, 'bad': 30, 'neutral': 10}

        good_ratio = good_count / total

        # Если больше good - повышаем шанс bad, и наоборот
        if good_ratio > 0.5:
            return {
                'good': 35,
                'bad': 55,
                'neutral': 10
            }
        else:
            # Больше bad на поле - повышаем шанс good (сильнее)
            return {
                'good': 60,
                'bad': 30,
                'neutral': 10
            }

    def handle_event(self, event):
        if event.type == KEYDOWN:
            if event.key == K_UP:
                self.rotate()

    def move_down(self):
        self.clear_grid()

        if self.can_move_down():
            self.grid_row += 1
            self.place_in_grid()
        else:
            self.apply_ability_on_contact()

            if self.can_move_down():
                self.grid_row += 1
                self.place_in_grid()
            else:
                self.bake()

    def move(self):
        self.frame_counter += 1

        if self.frame_counter % self.fail_speed == 0:
            self.move_down()

        keys = get_pressed()

        if keys[K_DOWN]:
            self.is_clicked['bottom'] = True
        if keys[K_LEFT]:
            self.is_clicked['left'] = True
        if keys[K_RIGHT]:
            self.is_clicked['right'] = True

        if self.frame_counter % 5 == 0:
            if self.is_clicked['bottom']:
                self.move_down()
            if self.is_clicked['left']:
                self.move_horizontal('left')
            if self.is_clicked['right']:
                self.move_horizontal('right')

            self.is_clicked = {
                'left': False,
                'right': False,
                'bottom': False,
            }

    def draw(self):
        for unit_row, row in enumerate(self.unit):
            for unit_col, cell in enumerate(row):
                if cell == 'X':
                    x = self.field_x + (self.grid_col + unit_col) * self.cell_size
                    y = self.field_y + (self.grid_row + unit_row) * self.cell_size

                    self.scr.blit(self.overlay, (x, y))
                    self.scr.blit(self.image, (x, y))

                    pg.draw.rect(
                        self.scr,
                        self.color,
                        (x, y, self.cell_size, self.cell_size),
                        2
                    )

    def apply_ability_on_contact(self):
        targets = self.get_contact_targets_below()

        for row, col in targets:
            target_cell = self.grid[row][col]

            if isinstance(target_cell, dict):
                self.apply_ability(target_cell, row, col)

    def get_contact_targets_below(self):
        targets = []

        for unit_row, row in enumerate(self.unit):
            for unit_col, cell in enumerate(row):
                if cell != 'X':
                    continue

                next_row = self.grid_row + unit_row + 1
                next_col = self.grid_col + unit_col

                if next_row >= len(self.grid):
                    continue

                next_cell = self.grid[next_row][next_col]

                if next_cell != '0' and next_cell != 'X':
                    if (next_row, next_col) not in targets:
                        targets.append((next_row, next_col))

        return targets

    def apply_ability(self, target_cell, row, col):
        if target_cell.get('unit_type') == 'neutral':
            # Кирпич с чем-то
            if self.audio_manager:
                self.audio_manager.play_sound('brick_vs_somebody')
            return

        if self.unit_type == 'good' and target_cell.get('unit_type') == 'good':
            # Хороший с хорошим
            if self.audio_manager:
                self.audio_manager.play_sound('good_vs_good')
            return

        is_baked_bad = (
            isinstance(target_cell, dict) and
            target_cell.get('unit_type') == 'bad' and
            target_cell.get('state') == 'baked'
        )

        is_baked_good = (
            isinstance(target_cell, dict) and
            target_cell.get('unit_type') == 'good' and
            target_cell.get('state') == 'baked'
        )

        # === ХОРОШИЙ ЮНИТ влияет на ПЛОХОЙ ===
        if self.unit_type == 'good' and is_baked_bad:
            # Хороший vs плохой
            if self.audio_manager:
                self.audio_manager.play_sound('good_vs_bad')
            
            if self.effect == 'destroy':
                self.grid[row][col] = '0'
                self.bad_destroyed += 1
                self.destroy_self()

            elif self.effect == 'heal':
                self.heal_neighbors(row, col)
                self.remove_contact_cells()
                self.bad_destroyed += 1
                self.destroy_self()

            elif self.effect == 'armor':
                if self.hp > 0:
                    virus_id = target_cell.get('virus_id')
                    if virus_id:
                        self.remove_virus(virus_id)
                        self.bad_destroyed += 1
                        self.hp -= 1
                        if self.hp <= 0:
                            self.destroy_self()

        # === ПЛОХОЙ ЮНИТ влияет на ХОРОШИЙ ===
        elif self.unit_type == 'bad' and is_baked_good:
            # Плохой vs хороший = хороший vs плохой
            if self.audio_manager:
                self.audio_manager.play_sound('good_vs_bad')
            
            self.grid[row][col] = '0'
            self.destroy_self()
        
        # === ПЛОХОЙ с ПЛОХИМ ===
        elif self.unit_type == 'bad' and target_cell.get('unit_type') == 'bad':
            if self.audio_manager:
                self.audio_manager.play_sound('bad_vs_bad')

    def heal_neighbors(self, center_row, center_col):
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue

                neighbor_row = center_row + dr
                neighbor_col = center_col + dc

                if 0 <= neighbor_row < len(self.grid) and 0 <= neighbor_col < len(self.grid[0]):
                    neighbor_cell = self.grid[neighbor_row][neighbor_col]

                    if isinstance(neighbor_cell, dict):
                        neighbor_cell['healed'] = True

    def place_in_grid(self):
        for unit_row, row in enumerate(self.unit):
            for unit_col, cell in enumerate(row):
                if cell == 'X':
                    self.grid[self.grid_row + unit_row][self.grid_col + unit_col] = 'X'

    def clear_grid(self):
        for row_index, row in enumerate(self.grid):
            for col_index, cell in enumerate(row):
                if cell == 'X':
                    self.grid[row_index][col_index] = '0'

    def can_move_down(self):
        self._is_move_down = True
        for unit_row, row in enumerate(self.unit):
            for unit_col, cell in enumerate(row):
                if cell == 'X':
                    next_row = self.grid_row + unit_row + 1
                    next_col = self.grid_col + unit_col

                    if next_row >= len(self.grid):
                        return False

                    next_cell = self.grid[next_row][next_col]

                    if next_cell != '0' and next_cell != 'X':
                        return False

        return True

    def can_move_left(self):
        for unit_row, row in enumerate(self.unit):
            for unit_col, cell in enumerate(row):
                if cell == 'X':
                    next_col = self.grid_col + unit_col - 1
                    next_row = self.grid_row + unit_row

                    if next_col < 0:
                        return False

                    next_cell = self.grid[next_row][next_col]
                    if next_cell != '0' and next_cell != 'X':
                        return False
        return True

    def can_move_right(self):
        for unit_row, row in enumerate(self.unit):
            for unit_col, cell in enumerate(row):
                if cell == 'X':
                    next_col = self.grid_col + unit_col + 1
                    next_row = self.grid_row + unit_row

                    if next_col >= len(self.grid[0]):
                        return False

                    next_cell = self.grid[next_row][next_col]
                    if next_cell != '0' and next_cell != 'X':
                        return False

        return True

    def move_horizontal(self, direction):
        if direction == 'left' and not self.can_move_left():
            self.apply_ability_on_contact_side('left')
            self.clear_grid()
            self.place_in_grid()
            return

        if direction == 'right' and not self.can_move_right():
            self.apply_ability_on_contact_side('right')
            self.clear_grid()
            self.place_in_grid()
            return

        self.clear_grid()

        if direction == 'left' and self.can_move_left():
            self.grid_col -= 1

        if direction == 'right' and self.can_move_right():
            self.grid_col += 1

        self.place_in_grid()

    def apply_ability_on_contact_side(self, direction):
        targets = self.get_contact_targets_side(direction)

        for row, col in targets:
            target_cell = self.grid[row][col]

            if isinstance(target_cell, dict):
                self.apply_ability(target_cell, row, col)

    def get_contact_targets_side(self, direction):
        targets = []
        offset_col = -1 if direction == 'left' else 1

        for unit_row, row in enumerate(self.unit):
            for unit_col, cell in enumerate(row):
                if cell != 'X':
                    continue

                next_row = self.grid_row + unit_row
                next_col = self.grid_col + unit_col + offset_col

                if next_col < 0 or next_col >= len(self.grid[0]):
                    continue

                next_cell = self.grid[next_row][next_col]

                if next_cell != '0' and next_cell != 'X':
                    if (next_row, next_col) not in targets:
                        targets.append((next_row, next_col))

        return targets

    def rotate_matrix(self):
        return [list(row) for row in zip(*self.unit[::-1])]

    def can_place_unit(self, test_unit, test_row, test_col):
        for unit_row, row in enumerate(test_unit):
            for unit_col, cell in enumerate(row):
                if cell == 'X':
                    grid_row = test_row + unit_row
                    grid_col = test_col + unit_col

                    if grid_row < 0 or grid_row >= len(self.grid):
                        return False

                    if grid_col < 0 or grid_col >= len(self.grid[0]):
                        return False

                    next_cell = self.grid[grid_row][grid_col]
                    if next_cell != '0' and next_cell != 'X':
                        return False

        return True

    def rotate(self):
        self.clear_grid()

        rotated_unit = self.rotate_matrix()

        if self.can_place_unit(rotated_unit, self.grid_row, self.grid_col):
            self.unit = rotated_unit

        self.place_in_grid()

    def destroy_self(self):
        for r in range(len(self.grid)):
            for c in range(len(self.grid[0])):
                cell = self.grid[r][c]
                if isinstance(cell, dict):
                    if cell.get('unit_type') == self.unit_type and cell.get('icon_name') == self.icon_name:
                        self.grid[r][c] = '0'
                        self.cleared_cells += 1
        
        self.clear_grid()
        self.is_baked = True

    def remove_virus(self, virus_id):
        for row_index, row in enumerate(self.grid):
            for col_index, cell in enumerate(row):
                if isinstance(cell, dict) and cell.get('virus_id') == virus_id:
                    self.grid[row_index][col_index] = '0'
                    self.cleared_cells += 1

    def remove_contact_cells(self):
        for unit_row, row in enumerate(self.unit):
            for unit_col, cell in enumerate(row):
                if cell == 'X':
                    grid_row = self.grid_row + unit_row
                    grid_col = self.grid_col + unit_col

                    if grid_row + 1 < len(self.grid):
                        below = self.grid[grid_row + 1][grid_col]
                        if isinstance(below, dict) and below.get('unit_type') == 'bad':
                            self.grid[grid_row][grid_col] = '0'

    def get_cleared_count(self):
        return self.cleared_cells

    def reset_cleared_count(self):
        self.cleared_cells = 0

    def get_bad_destroyed(self):
        return self.bad_destroyed

    def reset_bad_destroyed(self):
        self.bad_destroyed = 0

    def bake(self):
        import time
        virus_id = f"{self.icon_name}_{int(time.time() * 1000)}"

        for unit_row, row in enumerate(self.unit):
            for unit_col, cell in enumerate(row):
                if cell == 'X':
                    grid_row = self.grid_row + unit_row
                    grid_col = self.grid_col + unit_col

                    if 0 <= grid_row < len(self.grid) and 0 <= grid_col < len(self.grid[0]):
                        cell_data = {
                            'state': 'baked',
                            'unit_type': self.unit_type,
                            'icon_name': self.icon_name,
                            'effect': self.effect,
                            'healed': False,
                            'virus_id': virus_id
                        }
                        self.grid[grid_row][grid_col] = cell_data

        self.is_baked = True