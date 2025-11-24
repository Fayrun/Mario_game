import pygame
from support import import_folder
class Tile(pygame.sprite.Sprite):
    def __init__(self,size,x,y):
        super().__init__()
        self.image =pygame.Surface((size,size))
        self.rect = self.image.get_rect(topleft =(x,y))
    def update(self,shift):
        self.rect.x += shift

class StaticTile(Tile):
    def __init__(self,size,x,y,surface):
        super().__init__(size,x,y)
        self.image = surface
class Crate(StaticTile):
    def __init__(self,size,x,y):
        super().__init__(size,x,y,pygame.image.load('graphics_4/terrain/crate.png').convert_alpha())
        offset_y = y+ size
        self.rect = self.image.get_rect(bottomleft = (x,offset_y))
class Chest(StaticTile):
    def __init__(self,size,x,y):
        super().__init__(size,x,y,pygame.image.load('graphics_4/terrain/chest.png').convert_alpha())
        offset_y = y+ size
        self.rect = self.image.get_rect(bottomleft = (x,offset_y))
class Player(StaticTile):
    def __init__(self,size,x,y):
        super().__init__(size,x,y,pygame.image.load('graphics_4/character/idle/1.png').convert_alpha())
        offset_y = y+ size
        self.rect = self.image.get_rect(bottomleft = (x,offset_y))
class Enemy(StaticTile):
    def __init__(self,size,x,y):
        super().__init__(size, x, y, pygame.image.load('graphics_4/enemy/run/6.png').convert_alpha())
        offset_y = y+ size
        self.rect = self.image.get_rect(bottomleft = (x,offset_y))
class Cloud(StaticTile):
    def __init__(self,size,x,y):
        super().__init__(size, x, y, pygame.image.load('graphics_4/decoration/clouds/1.png').convert_alpha())
        offset_y = y + size
        self.rect = self.image.get_rect(bottomleft = (x,offset_y))
class Banner(StaticTile):
    def __init__(self,size,x,y):
        super().__init__(size, x, y, pygame.image.load('graphics_4/Banners/Carved_3Slides.png').convert_alpha())
        offset_y = y + size 
        self.rect = self.image.get_rect(bottomleft = (x,offset_y)) 
class Banner2(StaticTile):
    def __init__(self, size, x, y,path):
        super().__init__(size, x, y, pygame.image.load(path).convert_alpha())
        offset_y = y + size 
        self.rect = self.image.get_rect(bottomleft=(x, offset_y))
class AnimatedTile(Tile):
    def __init__(self,size,x,y,path):
        super().__init__(size,x,y)
        self.frames = import_folder(path) # Dùng biến frame để lưu các hình ảnh thông qua list
        self.frame_index = 0 #Khởi tạo chỉ số frame index = 0 tức là phần tử đầu tiên trong list 
        self.image = self.frames[self.frame_index] #Sau đó truyền frame_index vào list để duyệt
    def animate(self):
        self.frame_index +=0.15
        if self.frame_index >= len(self.frames):
            self.frame_index = 0
        self.image = self.frames[int(self.frame_index)]
        
    def update(self,shift):
        self.animate()
        self.rect.x += shift
        
class Coins(AnimatedTile):
    def __init__(self,size,x,y,path,value):
        super().__init__(size,x,y,path)
        center_x = x + int(size/2)
        center_y = y + int(size/2)
        self.rect = self.image.get_rect(center=(center_x,center_y))
        self.value = value
    
class Palms(AnimatedTile):
    def __init__(self,size,x,y,path,offset):
        super().__init__(size,x,y,path)
        offset_y = y - offset
        self.rect.topleft = (x,offset_y)
        