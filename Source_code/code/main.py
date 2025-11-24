import pygame
import sys
from setting import *
from level import Level
from overworld import Overworld
from homescreen import HomeScreen
from game_over import GameOver
from game_data import home_screen
from ui import UI

class Game:
    def __init__(self):
        self.max_level = 0
        self.max_heath = 100
        self.current_heath = 100
        self.coins = 0
        self.total_coins = 0
        self.level_bg_sound = pygame.mixer.Sound('audio/y2mate.com - Main Theme  Pirates of the Caribbean.mp3')
        self.overworld_bg_sound = pygame.mixer.Sound('audio/y2mate.com - Sea of Thieves  Grogg Mayles OST.mp3')
        self.home_screen = HomeScreen(screen)
        self.game_over_screen = GameOver(screen)
        # Overworld creation
        self.overworld = Overworld(0, self.max_level, screen, self.create_level) # Sử  dụng passing method as argument
        self.status = 'home'
        self.overworld_bg_sound.play(loops=-1)
        # User interface
        self.ui = UI(screen)
        
    def create_level(self, current_level): 
        self.level = Level(current_level, screen, self.create_overworld, self.change_coins, self.change_heath)
        self.status = 'level'
        self.overworld_bg_sound.stop()
        self.level_bg_sound.play(loops=-1)

    def create_overworld(self, current_level, new_max_level):
        if new_max_level > self.max_level:
            self.max_level = new_max_level
        self.overworld = Overworld(current_level, self.max_level, screen, self.create_level) # Sử  dụng passing method as argument
        self.status = 'overworld'
        self.level_bg_sound.stop()
        self.overworld_bg_sound.play(loops=-1)

    def change_coins(self, amount):
        self.coins += amount
        self.total_coins = self.coins

    def change_heath(self, amount):
        new_health = self.current_heath + amount
        self.current_heath = min(max(new_health, 0), self.max_heath)

    def check_game_over(self):
        if self.current_heath <= 0:
            self.current_heath = 100
            self.coins = 0
            self.overworld = Overworld(0, self.max_level, screen, self.create_level)
            self.status = 'game_over'
            self.level_bg_sound.stop()
            self.overworld_bg_sound.play(loops=-1)

    def run(self):
        keys = pygame.key.get_pressed()
        if self.status == 'home':
            self.home_screen.run()
            pygame.display.set_caption("Home screen")
        # Font chữ và màu sắc
            font = pygame.font.Font('graphics_4/ui/ARCADEPI.TTF',20)
            text_color = (255,255,255) 
        # Tạo văn bản
            text_surface = font.render("Press Enter to Start", True, text_color)
            text_surface2 = font.render("Welcome to Pirate of the Caribbean",True,text_color)
            screen.blit(text_surface, (screen_width // 2 - text_surface.get_width() // 2, screen_height // 2 - text_surface.get_height() // 2))
            screen.blit(text_surface2, (screen_width // 2 - text_surface2.get_width() // 2-120, screen_height // 2 - text_surface2.get_height() // 2-190))
            if keys[pygame.K_RETURN]:
                self.status = 'overworld'  # Chuyển sang trạng thái overworld khi nhấn Space
        elif self.status == 'overworld':
            self.overworld.run() 
            pygame.display.set_caption("Overworld")
             # Font chữ và màu sắc
            font = pygame.font.Font('graphics_4/ui/ARCADEPI.TTF',20)
            text_color = (0,0,0) 
        # Tạo văn bản
            text_surface = font.render("Press Esc to return", True, text_color)
            screen.blit(text_surface, (screen_width // 2 - text_surface.get_width() // 2, screen_height // 2 - text_surface.get_height() // 2 - 270))
            if keys[pygame.K_ESCAPE]:
                self.status = 'home'  # Chuyển sang trạng thái overworld 
        elif self.status == 'level':
            self.level.run()
            pygame.display.set_caption("Level")
            self.ui.show_heathbar(self.current_heath, self.max_heath)
            self.ui.show_coins(self.coins)
            self.check_game_over()
        elif self.status == 'game_over':
            self.game_over_screen.run()
            pygame.display.set_caption("game over")
            font1 = pygame.font.Font('graphics_4/ui/ARCADEPI.TTF', 36)
            font2 = pygame.font.Font('graphics_4/ui/ARCADEPI.TTF', 30)
            # Tạo văn bản sử dụng font đã định nghĩa
            score_text = font1.render("Your collected coin: {}".format(self.total_coins), True, (255, 255, 255))
            continue_text = font2.render("Press Enter to continue", True, (255, 255, 255))
            screen.blit(score_text, (screen_width // 2 - score_text.get_width() // 2, screen_height // 2 - score_text.get_height() // 2-180))
            screen.blit(continue_text, (screen_width // 2 - continue_text.get_width() // 2, screen_height // 2 - continue_text.get_height() // 2-65))
            # Vẽ các đoạn văn bản lên màn hình
            # Kiểm tra input từ người dùng để thoát khỏi màn hình game over
            keys = pygame.key.get_pressed()
            if keys[pygame.K_RETURN]:
                self.total_coins = 0
                self.status = 'overworld'
pygame.init()
screen = pygame.display.set_mode((screen_width, screen_height))
clock = pygame.time.Clock()
game = Game()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    game.run()
    pygame.display.update()
    clock.tick(60)