import pygame
from setting import vertical_tile_number,tile_size,screen_width
from tile import AnimatedTile,StaticTile
from support import import_folder
from random import choice,randint
class Sky:
    def __init__(self,horizon,style = 'level'):
        self.top = pygame.image.load('graphics_4/decoration/sky/sky_top.png').convert()
        self.bottom = pygame.image.load('graphics_4/decoration/sky/sky_bottom.png').convert()
        self.middle = pygame.image.load('graphics_4/decoration/sky/sky_middle.png').convert()
        self.horizon = horizon
        #stretch
        self.top = pygame.transform.scale(self.top,(screen_width,tile_size))
        self.bottom = pygame.transform.scale(self.bottom,(screen_width,tile_size))
        self.middle = pygame.transform.scale(self.middle,(screen_width,tile_size))
        self.style = style
        if self.style =='overworld':
            palms_surf = import_folder('graphics_4/overworld/palms')
            self.palms = []
            for surface in [choice(palms_surf) for image in range(10)]:
                x = randint(0,screen_width)
                y = (self.horizon * tile_size) + randint(50,100)
                rect = surface.get_rect(midbottom = (x,y))
                self.palms.append((surface,rect))
            cloud_surf = import_folder('graphics_4/overworld/clouds')
            self.cloud = []
            for surface in [choice(cloud_surf) for image in range(10)]:
                x = randint(0,screen_width)
                y = randint(0,(self.horizon * tile_size)- 100)
                rect = surface.get_rect(midbottom = (x,y))
                self.cloud.append((surface,rect))

    def draw(self,surface):
        for row in range(vertical_tile_number): # Ta duyệt qua Vertical_tile_number(Số lượng tile trên 1 hàng dọc) 
            y = row * tile_size #Do Vertical_tile_number ta * tile_size để khởi tạo screen_height
            #Dựa vào horizon mà ta truyền vào,ta sẽ so sánh và phân vùng trời thành 3 phần
            if row < self.horizon: 
                surface.blit(self.top,(0,y))
            elif row == self.horizon:
                surface.blit(self.middle,(0,y))
            else: 
                surface.blit(self.bottom,(0,y))
        if self.style == 'overworld':
            for palm in self.palms:
                surface.blit(palm[0],palm[1])
            for cloud in self.cloud:
                surface.blit(cloud[0],cloud[1])
                
class Water:
    def __init__(self,top,level_width):
        water_start = -screen_width
        water_tile_width = 192 #Kích thước có sẵn của file png
        tile_x_amount =  int((level_width + screen_width *2) / water_tile_width)
        self.water_sprite = pygame.sprite.Group()
        
        for tile in range(tile_x_amount):
            x = tile * water_tile_width + water_start
            y = top 
            sprite = AnimatedTile(192,x,y,'graphics_4/decoration/water')
            self.water_sprite.add(sprite)
    def draw(self,surface,shift):
        self.water_sprite.update(shift)
        self.water_sprite.draw(surface)
        
class Cloud:
        def __init__(self,horizon,level_width,cloud_number,style = 'level'):
            cloud_surf_list = import_folder('graphics_4/decoration/clouds')
            min_x = screen_width
            max_x = level_width + screen_width
            min_y = 0
            max_y = horizon
            self.cloud_sprite = pygame.sprite.Group()
            self.style = style 
            
            
            for cloud in range(cloud_number):
                cloud = choice(cloud_surf_list)
                x = randint(min_x,max_x) 
                y = randint(min_y,max_y)
                sprite = StaticTile(0,x,y,cloud)
                self.cloud_sprite.add(sprite)
        def draw(self,surface,shift):
            self.cloud_sprite.update(shift)
            self.cloud_sprite.draw(surface)
            
            