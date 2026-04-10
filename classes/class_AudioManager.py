import pygame as pg
from random import choice

class AudioManager:
    def __init__(self):
        pg.mixer.init()
        
        # Фоновая музыка
        self.bg_tracks = [
            'sounds/bg/02-a-type-music-version-1_1.mp3',
            'sounds/bg/03-b-type-music.mp3',
            'sounds/bg/04-c-type-music.mp3',
        ]
        
        # Звуки событий
        self.sounds = {
            'good_vs_bad': 'sounds/game/Noise_delete_win11.mp3',
            'good_vs_good': 'sounds/game/Noise_connect_good_good.mp3',
            'bad_vs_bad': 'sounds/game/Noise_connect_bad_bad.mp3',
            'brick_vs_somebody': 'sounds/game/Noise_connect_brick_somebody.mp3',
        }
        
        # Загружаем звуки
        self.loaded_sounds = {}
        for name, path in self.sounds.items():
            try:
                self.loaded_sounds[name] = pg.mixer.Sound(path)
                
                # Увеличиваем громкость для good_vs_bad
                if name == 'good_vs_bad':
                    self.loaded_sounds[name].set_volume(1.0)  # Максимальная громкость
                else:
                    self.loaded_sounds[name].set_volume(0.5)  # Средняя громкость для остальных
            except Exception as e:
                print(f"Не удалось загрузить звук {path}: {e}")

        
        # Текущий трек
        self.current_bg_index = 0
        self.bg_music_playing = False

    def play_bg_music(self):
        """Запускает фоновую музыку"""
        if not self.bg_music_playing:
            track = self.bg_tracks[self.current_bg_index]
            try:
                pg.mixer.music.load(track)
                pg.mixer.music.play(-1)  # Бесконечный повтор
                pg.mixer.music.set_volume(0.3)
                self.bg_music_playing = True
            except Exception as e:
                print(f"Не удалось загрузить музыку {track}: {e}")

    def switch_bg_track(self):
        """Переключает на следующий фоновый трек"""
        self.current_bg_index = (self.current_bg_index + 1) % len(self.bg_tracks)
        track = self.bg_tracks[self.current_bg_index]
        try:
            pg.mixer.music.load(track)
            pg.mixer.music.play(-1)
            pg.mixer.music.set_volume(0.3)
        except Exception as e:
            print(f"Не удалось загрузить музыку {track}: {e}")

    def play_sound(self, sound_name):
        """Воспроизводит звук события"""
        if sound_name in self.loaded_sounds:
            self.loaded_sounds[sound_name].play()

    def stop_bg_music(self):
        """Останавливает фоновую музыку"""
        pg.mixer.music.stop()
        self.bg_music_playing = False