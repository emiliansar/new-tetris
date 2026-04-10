import pygame as pg
from classes.containers.class_Battlefield import Battlefield
from classes.containers.class_Abilities import Abilities
from classes.class_GameOver import GameOver
from classes.class_ButtonReset import BtnReset
from classes.class_Victory import Victory
from classes.class_AudioManager import AudioManager

class Game:
    def __init__(self, screen):
        self.scr = screen
        self.width = screen.get_width()
        self.height = screen.get_height()

        self.total_cleared = 0
        self.is_victory = False
        self.level = 1
        self.prev_level = 1

        self.audio = AudioManager()

        self.battlefield = Battlefield(self.scr, self.level, self.audio)
        self.abilities = Abilities(
            self.scr,
            self.battlefield.field_x,
            self.battlefield.field_y,
            self.battlefield.field_width,
            self.battlefield.field_height
        )
        self.game_over = GameOver(self.scr)
        self.btn_reset = BtnReset(self.scr)
        self.victory = Victory(self.scr)

        # Запускаем фоновую музыку
        self.audio.play_bg_music()

        self.calculate_points()

    def reset(self):
        self.is_victory = False
        self.level = 1
        self.prev_level = 1
        self.battlefield = Battlefield(self.scr, self.level, self.audio)
        self.abilities.reset()
        self.total_cleared = 0

    def handle_event(self, event):
        if getattr(self.battlefield, 'is_game_over', False):
            if event.type == pg.KEYDOWN and event.key == pg.K_r:
                self.reset()
            if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                if self.btn_reset.is_clicked(event.pos, True):
                    self.reset()
            return

        if self.is_victory:
            if event.type == pg.KEYDOWN and event.key == pg.K_r:
                self.reset()
            return

        if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            if not self.abilities.active_ability:
                self.abilities.handle_click(event.pos)
            elif self.abilities.active_ability:
                self.apply_ability(event.pos)
                return

        self.battlefield.handle_event(event)

    def move(self):
        if getattr(self.battlefield, 'is_game_over', False):
            return

        if self.is_victory:
            return

        self.battlefield.move()
        
        cleared = self.battlefield.get_cleared_count()
        self.total_cleared += cleared
        self.battlefield.reset_cleared_count()
        
        bad_destroyed = self.battlefield.get_bad_destroyed()
        self.total_cleared += bad_destroyed
        self.battlefield.reset_bad_destroyed()
        
        self.calculate_points()

    def draw(self):
        self.scr.fill((0, 0, 0))
        self.battlefield.draw()
        self.abilities.draw()

        if getattr(self.battlefield, 'is_game_over', False):
            overlay = pg.Surface((self.width, self.height), pg.SRCALPHA)
            overlay.fill((255, 255, 255, 180))
            self.scr.blit(overlay, (0, 0))

            self.game_over.update()
            self.btn_reset.update()

        if self.is_victory:
            overlay = pg.Surface((self.width, self.height), pg.SRCALPHA)
            overlay.fill((255, 255, 255, 200))
            self.scr.blit(overlay, (0, 0))
            self.victory.update()

    def count_good_cells(self):
        count = 0
        for row in self.battlefield.grid:
            for cell in row:
                if isinstance(cell, dict) and cell.get('unit_type') == 'good':
                    count += 1
        return count

    def calculate_points(self):
        current_good = self.count_good_cells()
        self.abilities.update_points(current_good * 2 + self.total_cleared, self.total_cleared)
        
        old_level = self.level
        if self.abilities.mission_points >= 15:
            self.level = 2
        else:
            self.level = 1
        
        # Обновляем уровень в battlefield и unit_figure
        if old_level != self.level:
            self.battlefield.level = self.level
            self.battlefield.unit_figure.level = self.level
            # Переключаем музыку при повышении уровня
            self.audio.switch_bg_track()

    def apply_ability(self, pos):
        ability_key = self.abilities.active_ability
        if not ability_key:
            return
                
        ability = self.abilities.get_ability_info(ability_key)
            
        field_x = self.battlefield.field_x
        field_y = self.battlefield.field_y
        field_width = self.battlefield.field_width
        field_height = self.battlefield.field_height
        cell_size = self.battlefield.cell_size
            
        if not (field_x <= pos[0] <= field_x + field_width and 
                field_y <= pos[1] <= field_y + field_height):
            self.abilities.active_ability = None
            return
            
        col = (pos[0] - field_x) // cell_size
        row = (pos[1] - field_y) // cell_size
            
        if 0 <= row < 8 and 0 <= col < 8:
            if ability_key == 'delete_1':
                self.battlefield.grid[row][col] = '0'
                self.abilities.deduct_points(ability['cost'])
                self.total_cleared += 1
                self.audio.play_sound('good_vs_bad')
                    
            elif ability_key == 'delete_9':
                for dr in range(-1, 2):
                    for dc in range(-1, 2):
                        r, c = row + dr, col + dc
                        if 0 <= r < 8 and 0 <= c < 8:
                            self.battlefield.grid[r][c] = '0'
                self.abilities.deduct_points(ability['cost'])
                self.total_cleared += 9
                self.audio.play_sound('good_vs_bad')
                    
            elif ability_key == 'reset':
                for r in range(8):
                    for c in range(8):
                        self.battlefield.grid[r][c] = '0'
                self.abilities.deduct_points(ability['cost'])
                self.is_victory = True
                self.audio.play_sound('good_vs_bad')
            
        self.abilities.active_ability = None