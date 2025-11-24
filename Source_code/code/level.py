import pygame
from support import import_csv_layout,import_cut_graphic
from setting import tile_size,screen_height,screen_width
from tile import Tile,StaticTile,Crate,Coins,Palms
from enemy import Enemy
from decoration import Sky,Water,Cloud
from player import  Player
from particle import Particle_Effect
from game_data import levels
class Level:
    def __init__(self,current_level,surface,create_overworld,change_coins,change_heath):
        #General setup
        self.display_surface = surface
        self.world_shift = 0
        self.current_x = None
        
        #Audio
        self.coin_sound = pygame.mixer.Sound('audio/effects/Mario-coin-sound.mp3')
        self.coin_sound.set_volume(0.5)
        self.stomp_sound = pygame.mixer.Sound('audio/effects/stomp.wav')
        #Overworld connection 
        self.create_overworld = create_overworld
        self.current_level = current_level
        level_data = levels[self.current_level]
        self.new_max_level = level_data['unlock']
        #Player setup
        player_layout = import_csv_layout(level_data['player'])
        self.player = pygame.sprite.GroupSingle()
        self.goal = pygame.sprite.GroupSingle()
        self.player_setup(player_layout,change_heath)
        self.heath = change_heath
        #user interface
        self.change_coins = change_coins
        #Dust
        self.dust_sprite = pygame.sprite.GroupSingle()
        self.player_on_ground = False
        self.explosion_sprite = pygame.sprite.Group()
        #Terrain setup
        terrain_layout = import_csv_layout(level_data['terrain'])
        self.terrain_sprites = self.create_tile_group(terrain_layout,'terrain') #Dùng để xác định Terrain graphic
        #Grass setup
        grass_layout = import_csv_layout(level_data['grass'])
        self.grass_sprites = self.create_tile_group(grass_layout,'grass')
        #Crate setup
        crate_layout = import_csv_layout(level_data['crate'])
        self.crate_sprites = self.create_tile_group(crate_layout,'crate')
        #Coin setup
        coins_layout = import_csv_layout(level_data['coin'])
        self.coins_sprites = self.create_tile_group(coins_layout,'coin') 
        #foreground plams:
        fg_palms_layout = import_csv_layout(level_data['fg_palms'])
        self.fg_palms_sprites = self.create_tile_group(fg_palms_layout,'fg_palms')
        #Background Palms
        bg_palms_layout = import_csv_layout(level_data['BG_palms'])
        self.bg_palms_sprites = self.create_tile_group(bg_palms_layout,'BG_palms')
        #Enemies setup
        enemies_layout = import_csv_layout(level_data['enemies'])
        self.enemies_sprites = self.create_tile_group(enemies_layout,'enemies')
        #Constraint
        constraint_layout = import_csv_layout(level_data['constraints'])
        self.constraint_sprites = self.create_tile_group(constraint_layout,'constraints')
        
        #Decoration
        self.sky = Sky(8)
        level_width = len(terrain_layout[0])*tile_size #Để tìm độ dài của level,ta cần tìm độ dài của list(terrain_layout) * tile_size
        self.water = Water(screen_height - 65,level_width)
        self.clouds = Cloud(350,level_width,30)
    def create_tile_group(self,layout,type):
        sprite_group = pygame.sprite.Group()
        for row_index,row in enumerate(layout):
            for col_index,val in enumerate(row):
                if val != '-1': #Khi ta import biến terrain_layout thì thực chất ta import 1 chuỗng string 
                    x = col_index * tile_size
                    y = row_index *tile_size
                    if type == 'terrain':
                        terrain_tile_list = import_cut_graphic('graphics_4/terrain/terrain_tiles.png')
                        tile_surface = terrain_tile_list[int(val)]
                        sprite = StaticTile(tile_size,x,y,tile_surface) #Với mỗi terrain graphic ta sẽ có thông tin độ lớn và vị trí
                    if type =='grass':
                        grass_tile_list = import_cut_graphic('graphics_4/decoration/grass/grass.png')
                        tile_surface = grass_tile_list[int(val)]
                        sprite = StaticTile(tile_size,x,y,tile_surface) #Với mỗi grass graphic ta sẽ có thông tin độ lớn và vị trí
                    if type == 'crate': #Khác với grass và terrain,crate là single graphic nên ko cần blit
                        sprite = Crate(tile_size,x,y)
                    if type == 'coin':
                        if val == '0': sprite = Coins(tile_size,x,y,'graphics_4/coins/gold',2)
                        if val == '1': sprite = Coins(tile_size,x,y,'graphics_4/coins/silver',1)
                    if type == 'fg_palms':
                        if val == '0':
                            sprite = Palms(tile_size,x,y,'graphics_4/terrain/palm_small',38)
                        if val =='4':
                            sprite = Palms(tile_size,x,y,'graphics_4/terrain/palm_large',70)
                    if type == 'BG_palms':
                        sprite = Palms(tile_size,x,y,'graphics_4/terrain/palm_bg',60)
                    if type == 'enemies':
                        sprite = Enemy(tile_size,x,y)
                    if type == 'constraints':
                        sprite = Tile(tile_size,x,y)
                    
                    sprite_group.add(sprite)
                        
                        
        return sprite_group
    def player_setup(self,layout,change_heath):
        for row_index,row in enumerate(layout):
            for col_index,val in enumerate(row):
                x = col_index * tile_size
                y = row_index *tile_size
                if val == '0': 
                    sprite = Player((x,y),self.display_surface,self.create_jump_particle,change_heath)
                    self.player.add(sprite)
                if val == '1':
                    hat_surf = pygame.image.load('graphics_4/character/hat.png').convert_alpha()
                    sprite = StaticTile(tile_size,x,y,hat_surf)
                    self.goal.add(sprite)        
    def enemy_collision_reverse(self):
        for enemy in self.enemies_sprites.sprites(): #Duyệt từng enemy
            if pygame.sprite.spritecollide(enemy,self.constraint_sprites,False):#Nếu enemy xảy ra va chạm với constraint
                enemy.reverse() #Gọi hàm reverse để thay đổi x,qua đó khiến enemy di chuyển ngược lại
    def create_jump_particle(self,pos):
        #Kiểm tra hướng của player để đưa hiệu ứng khi jump vào giữa player
        if self.player.sprite.facing_right:
            pos -=pygame.math.Vector2(10,5)
        else:
            pos +=pygame.math.Vector2(10,-5)
        jump_particle_sprite = Particle_Effect(pos,'jump')
        self.dust_sprite.add(jump_particle_sprite)
    def horizontal_movement_collision(self): # Thiết lập va chạm theo trục Ox
        player = self.player.sprite 
        player.collision_rect.x += player.direction.x * player.speed #Cập nhật hướng di chuyển của player
        colliable = self.terrain_sprites.sprites() + self.crate_sprites.sprites() + self.fg_palms_sprites.sprites()
        for sprite in colliable:
            if sprite.rect.colliderect(player.collision_rect): #Néu xảy ra va chạm
                if player.direction.x < 0: #Hướng player < 0 tức đang di chuyển sang trái
                    player.collision_rect.left = sprite.rect.right #Cập nhật hướng thành bên phải của vật cản
                    player.on_left = True
                    self.current_x = player.rect.left
                elif player.direction.x >0: #Hướng bên phải của player 
                    player.collision_rect.right = sprite.rect.left #Cập nhật hướng bên trái thành bên phải của vật cản
                    player.on_right = True
                    # self.current_x = player.rect.right
    def vertical_movement_collision(self):#Xử lý vao trạm theo trục Oy
        player = self.player.sprite
        player.apply_gravity()
        colliable = self.terrain_sprites.sprites() + self.crate_sprites.sprites() + self.fg_palms_sprites.sprites()
        for sprite in colliable: # Duyệt qua toàn bộ các đối tượng xảy ra va chạm(ở đây là các khối hcn)
            if sprite.rect.colliderect(player.collision_rect): #Néu xảy ra va chạm
                if player.direction.y > 0: 
                    player.collision_rect.bottom = sprite.rect.top  #Cập nhật hướng thành bên trên của vật cản
                    player.direction.y = 0 # Cần xét nó = 0 vì mỗi lần gọi hà vertical trong lực sẽ luôn tăng
                    player.on_ground = True
                elif player.direction.y < 0: 
                    player.collision_rect.top = sprite.rect.bottom #Cập nhật hướng bên trên thành bên dưới của vật cản (thường nếu xài jump và va chạm )
                    player.direction.y = 0
                    player.on_ceiling = True
        if player.on_ground and player.direction.y < 0  or player.direction.y >1: #Nếu status on_ground = True mà hướng trục y của nhân vật khác 0 tức là đang rơi hoạc nhảy,ta cần cập nhật lại
            player.on_ground = False
    def scroll_x(self):
        player = self.player.sprite
        player_x = player.rect.centerx    
        direction_x = player.direction.x
        if player_x <screen_width /4 and direction_x <0:
            self.world_shift = 8
            player.speed = 0
        elif player_x >screen_width - (screen_width/4) and direction_x > 0:
            self.world_shift = -8
            player.speed = 0
        else:
            self.world_shift = 0
            player.speed =8
    def get_player_on_round(self):
        if self.player.sprite.on_ground:
            self.player_on_ground = True 
        else:
            self.player_on_ground = False
    def landing_dust(self):
        if not self.player_on_ground and self.player.sprite.on_ground and not self.dust_sprite.sprites():
            if self.player.sprite.facing_right:
                offset = pygame.math.Vector2(10,15)
            else:
                offset = pygame.math.Vector2(-10,15)
            fall_dust_particle = Particle_Effect(self.player.sprite.rect.midbottom - offset,'land')
            self.dust_sprite.add(fall_dust_particle)
    def check_death(self):
        if self.player.sprite.rect.top > screen_height: 
            self.heath(-100)
            self.create_overworld(self.current_level,0)
    def check_win(self):
        if pygame.sprite.spritecollide(self.player.sprite,self.goal,False):
            self.heath(100)
            self.create_overworld(self.current_level,self.new_max_level)
    def check_coins_collision(self):
        collided_coins = pygame.sprite.spritecollide(self.player.sprite,self.coins_sprites,True)
        if collided_coins:
            for coin in collided_coins:
                self.change_coins(coin.value)
                self.coin_sound.play()
    
    def check_enemy_collision(self):  # Kiểm tra va chạm giữa enemy và player
        enemy_collisions = pygame.sprite.spritecollide(self.player.sprite, self.enemies_sprites, False)  # Khởi tạo danh sách kiểm tra va chạm
        if enemy_collisions:  # Nếu có va chạm
            for enemy in enemy_collisions:
                enemy_center = enemy.rect.centery
                enemy_top = enemy.rect.top
                player_bottom = self.player.sprite.rect.bottom
            # Kiểm tra va chạm giữa player và enemy. Ở đây, ta kiểm tra khoảng cách từ enemy_center (điểm giữa enemy) đến player_bottom (phần dưới của player) và kiểm tra hướng va chạm (player.direction.y >= 0)
                if enemy_top < player_bottom < enemy_center and self.player.sprite.direction.y >= 0:
                    self.stomp_sound.play()
                    self.player.sprite.direction.y = -15
                    explosion_sprite = Particle_Effect(enemy.rect.center, 'explosion')
                    self.explosion_sprite.add(explosion_sprite)
                    enemy.kill()
                else:
                    self.player.sprite.get_damge()
                    

    def run(self):
        #Run the entire game / Level
        #Decoration:
        #Sky
        self.sky.draw(self.display_surface)
        #Cloud
        self.clouds.draw(self.display_surface,self.world_shift)
        
        #BG_Palms
        self.bg_palms_sprites.draw(self.display_surface)
        self.bg_palms_sprites.update(self.world_shift)
        #Dust particle 
        self.dust_sprite.update(self.world_shift)
        self.dust_sprite.draw(self.display_surface)
        #Terrain 
        self.terrain_sprites.draw(self.display_surface)
        self.terrain_sprites.update(self.world_shift)
        #Enemy
        self.enemies_sprites.update(self.world_shift)
        self.constraint_sprites.update(self.world_shift)
        self.enemy_collision_reverse()
        self.enemies_sprites.draw(self.display_surface)
        self.explosion_sprite.update(self.world_shift)
        self.explosion_sprite.draw(self.display_surface)
        #crate 
        self.crate_sprites.draw(self.display_surface)
        self.crate_sprites.update(self.world_shift)
        #grass
        self.grass_sprites.draw(self.display_surface)
        self.grass_sprites.update(self.world_shift)
        
        #Coins 
        self.coins_sprites.draw(self.display_surface)
        self.coins_sprites.update(self.world_shift)
        
        #FG_Palms
        self.fg_palms_sprites.draw(self.display_surface)
        self.fg_palms_sprites.update(self.world_shift)
        
        #Player
        self.player.update()
        self.horizontal_movement_collision()
        self.get_player_on_round()
        self.vertical_movement_collision()
        self.landing_dust()
        self.scroll_x()
        self.player.draw(self.display_surface)
        self.goal.update(self.world_shift)
        self.goal.draw(self.display_surface)
        
        self.check_death()
        self.check_coins_collision()
        self.check_enemy_collision()
        self.check_win()
        #Water
        self.water.draw(self.display_surface,self.world_shift)