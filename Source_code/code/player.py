import pygame
from support import import_folder
from math import sin
class Player(pygame.sprite.Sprite):
    def __init__(self,pos,surface,create_jump_particle,change_heath):
        super().__init__()
        self.import_character_assets()
        self.frame_index = 0
        self.animation_speed = 0.15
        self.image = self.animations['idle'][self.frame_index]
        self.rect = self.image.get_rect(topleft = pos)
        
        #Audio
        self.jump_sound = pygame.mixer.Sound('audio/effects/maro-jump-sound-effect_1.mp3')
        self.jump_sound.set_volume(0.3)
        self.hit_sound = pygame.mixer.Sound('audio/effects/y2mate.com - Super Mario 64 Damage Sound Effect.mp3')
        #dust particles
        self.import_dust_run_particles()
        self.dust_frame_index = 0
        self.dust_animation_speed = 0.15
        self.display_surface = surface
        self.create_jump_particle = create_jump_particle
        #Player movement:
        self.direction = pygame.math.Vector2(0,0) # Sử dụng vector để biểu diễn hướng
        self.speed = 8
        self.gravity = 0.8 # Thiết lập trọng lực
        self.jump_speed = -20 #Tốc độ nhảy
        # Dùng để khởi tạo 1 rectengle mới ngay bên trong rectengle của player,dùng để check va chạm giữa player và vật thể (ko tính vũ khi của player cầm)
        self.collision_rect = pygame.Rect(self.rect.topleft,(50,self.rect.height)) #Vị trí khỏi tạo chính là ngay góc trái trên cùng của rectengle player,về size thì width sẽ là 50 (file png width = 74 nên tự ước tính,height sẽ là height của rectengle player)
        # Player status
        self.status = 'idel'
        self.facing_right = True #Khỏi tạo trạng thái nhân vật đang quay về bên phải
        #Để hoạt ảnh nhân vật cân đối,ta cần biết tình trạng nhân vật khi xảy ra va chạm với vật thể
        self.on_ground = False
        self.on_ceiling = False
        self.on_right = False
        self.on_left = False
        #Heath managment:
        self.change_heath = change_heath
        self.invisible = False
        self.invisibility_duration = 500
        self.hurt_time = 0
    def import_character_assets(self):
        character_path ='graphics_4/character/'
        self.animations ={'idle':[],'run':[],'jump':[],'fall':[]}
        for animtion in self.animations.keys():
            fullpath = character_path + animtion
            self.animations[animtion] = import_folder(fullpath)
    def import_dust_run_particles(self):
        self.dust_run_particles = import_folder('graphics_4/character/dust_particles/run')
    def run_dust_animation(self):
        if self.status == 'run'and self.on_ground:
            self.dust_frame_index +=self.dust_animation_speed
            if self.dust_frame_index >= len(self.dust_run_particles):
                self.dust_frame_index = 0
            dust_particle = self.dust_run_particles[int(self.dust_frame_index)]
            
            if self.facing_right:
                pos = self.rect.bottomleft - pygame.math.Vector2(6,10)
                self.display_surface.blit(dust_particle,pos)
            else:
                flipped_dust_particle = pygame.transform.flip(dust_particle,True,False)
                pos = self.rect.bottomright - pygame.math.Vector2(6,10)
                self.display_surface.blit(flipped_dust_particle,pos)
    def animate(self):
        animation = self.animations[self.status]
        #loop over frame index 
        self.frame_index += self.animation_speed
        if self.frame_index >= len(animation):
            self.frame_index = 0
        image = animation[int(self.frame_index)]
        if self.facing_right: #Nếu nhân vật đang quay về bên phải thì giữ nguyên 
            self.image = image
            self.rect.bottomleft = self.collision_rect.bottomleft#Nếu player hướng sang phải,ta cần rectengle của player follow theo hướng của rectengle collision
        else: # Nếu ko quay sang phải tức là quay sang trái,ta dùng phương thức transform.flip để lật ảnh
            flipped_image = pygame.transform.flip(image,True,False) 
            self.image = flipped_image
            self.rect.bottomright = self.collision_rect.bottomright
        if self.invisible:
            alpha = self.wave_value()
            self.image.set_alpha(alpha)
        else:
            self.image.set_alpha(255)
        self.rect = self.image.get_rect(midbottom = self.rect.midbottom)
    def get_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_RIGHT]:
            self.direction.x = 1
            self.facing_right = True
        elif keys[pygame.K_LEFT]:
            self.direction.x = -1
            self.facing_right = False
        else:
            self.direction.x = 0
        if keys[pygame.K_SPACE] and self.on_ground:
            self.jump()
            self.create_jump_particle(self.rect.midbottom)
    def get_status(self):#Để hoạt ảnh player chuyển động theo ý muốn,ta cần biết tình trạng hiện tại(bao gồm mặc định khi đứng trên vật cản,jump,fall,run left or right)
        if self.direction.y < 0: #Hướng nhân vật < 0 tức nhân vật đang nhảy
            self.status = 'jump'
        elif self.direction.y > 1:
            self.status = 'fall'
        else:#Trường hợp truc y = 0 thì tức đang đứng trên vật thể,lúc này sẽ có 2 trường hợp là nhân vật hướng sang trái hoặc phải
            if self.direction.x != 0: # Nếu toạ đô x khác 0 tức là nhân vật đang di chuyển
               self.status ='run'
            else:
                self.status = 'idle'
    def apply_gravity(self):
        self.direction.y += self.gravity
        self.collision_rect.y +=self.direction.y
    def jump(self):
        self.direction.y = self.jump_speed
        self.jump_sound.play()
    def get_damge(self):#Do pygame check collision trên từng khung hình,nên ta cần đặt ra giới hạn để pygame nhận biết khoảng cách thời gian giữa các khung hình để player kiểm phản ứng
        if not self.invisible: 
            self.hit_sound.play()
            self.change_heath(-10)
            self.invisible = True
            self.hurt_time = pygame.time.get_ticks()
    def invicibility_time(self):#Hàm kiểm tra thời gian cho phép player ko bị trừ hp sau khi xảy ra va chạm với enemy
        if self.invisible:
            current_time = pygame.time.get_ticks()
            if current_time - self.hurt_time >= self.invisibility_duration:
                self.invisible = False
    def wave_value(self):
        value = sin(pygame.time.get_ticks())
        if value >= 0: return 255
        else: return 0
    def update(self):
        self.get_input()
        self.get_status()
        self.animate()
        self.run_dust_animation()
        self.invicibility_time()
        self.wave_value()