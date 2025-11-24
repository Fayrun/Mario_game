import pygame
from support import import_csv_layout, import_cut_graphic
from setting import tile_size, screen_height, screen_width
from tile import StaticTile, Crate, Coins, Palms,Cloud,Banner2,Chest
from decoration import Sky, Water
from game_data import levels,game_over

class GameOver:
    def __init__(self,surface):
        self.display_surface = surface
        self.world_shift = 0
        game_over_data = game_over

        #Terrain setup
        terrain_layout = import_csv_layout(game_over_data['terrain'])
        self.terrain_sprites = self.create_tile_group(terrain_layout,'terrain') #Dùng để xác định Terrain graphic
        #Grass setup
        grass_layout = import_csv_layout(game_over_data['grass'])
        self.grass_sprites = self.create_tile_group(grass_layout,'grass')
        #Crate setup
        crate_layout = import_csv_layout(game_over_data['crate'])
        self.crate_sprites = self.create_tile_group(crate_layout,'crate')
        #Coin setup
        coins_layout = import_csv_layout(game_over_data['coin'])
        self.coins_sprites = self.create_tile_group(coins_layout,'coin') 
        #foreground plams:
        fg_palms_layout = import_csv_layout(game_over_data['fg_palms'])
        self.fg_palms_sprites = self.create_tile_group(fg_palms_layout,'fg_palms')
        #Background Palms
        bg_palms_layout = import_csv_layout(game_over_data['BG_palms'])
        self.bg_palms_sprites = self.create_tile_group(bg_palms_layout,'BG_palms')
        banner_layout = import_csv_layout(game_over_data['banner'])
        self.banner_sprites = self.create_tile_group(banner_layout,'banner')
        chest_layout = import_csv_layout(game_over_data['chest'])
        self.chest_sprites = self.create_tile_group(chest_layout,'chest')
        #Decoration
        self.sky = Sky(8)
        level_width = len(terrain_layout[0])*tile_size #Để tìm độ dài của level,ta cần tìm độ dài của list(terrain_layout) * tile_size
        self.water = Water(screen_height - 65,level_width)
        cloud_layout = import_csv_layout(game_over_data['cloud'])
        self.cloud_sprites = self.create_tile_group(cloud_layout,'cloud')

    def create_tile_group(self, layout, type):
        sprite_group = pygame.sprite.Group()
        for row_index, row in enumerate(layout):
            for col_index, val in enumerate(row):
                if val != '-1':
                    x = col_index * tile_size
                    y = row_index * tile_size
                    if type == 'terrain':
                        terrain_tile_list = import_cut_graphic('graphics_4/terrain/terrain_tiles.png')
                        tile_surface = terrain_tile_list[int(val)]
                        sprite = StaticTile(tile_size, x, y, tile_surface)
                    elif type == 'grass':
                        grass_tile_list = import_cut_graphic('graphics_4/decoration/grass/grass.png')
                        tile_surface = grass_tile_list[int(val)]
                        sprite = StaticTile(tile_size, x, y, tile_surface)
                    elif type == 'crate':
                        sprite = Crate(tile_size, x, y)
                    elif type == 'coin':
                        if val == '0':
                            sprite = Coins(tile_size, x, y, 'graphics_4/coins/gold', 2)
                        elif val == '1':
                            sprite = Coins(tile_size, x, y, 'graphics_4/coins/silver', 1)
                    elif type == 'fg_palms':
                        if val == '0':
                            sprite = Palms(tile_size, x, y, 'graphics_4/terrain/palm_small', 38)
                        elif val == '4':
                            sprite = Palms(tile_size, x, y, 'graphics_4/terrain/palm_large', 70)
                    elif type == 'BG_palms':
                        sprite = Palms(tile_size, x, y, 'graphics_4/terrain/palm_bg', 60)
                    elif type == 'chest':
                        sprite = Chest(tile_size, x, y)
                    elif type == 'cloud':
                        sprite = Cloud(tile_size,x,y)
                    elif type == 'banner':
                        if val == '26':
                            sprite = Banner2(tile_size,x,y,'graphics_4/Banner2/1.png')
                        elif val == '27':
                            sprite = Banner2(tile_size,x,y,'graphics_4/Banner2/2.png')
                        elif val == '28':
                            sprite = Banner2(tile_size,x,y,'graphics_4/Banner2/3.png')
                        elif val == '29':
                            sprite = Banner2(tile_size,x,y,'graphics_4/Banner2/4.png')
                        elif val == '30':
                            sprite = Banner2(tile_size,x,y,'graphics_4/Banner2/5.png')
                        elif val == '31':
                            sprite = Banner2(tile_size,x,y,'graphics_4/Banner2/6.png')
                        elif val == '16':
                            sprite = Banner2(tile_size,x,y,'graphics_4/Banner2/7.png')
                        elif val == '17':
                            sprite = Banner2(tile_size,x,y,'graphics_4/Banner2/8.png')
                        elif val == '18':
                            sprite = Banner2(tile_size,x,y,'graphics_4/Banner2/9.png')
                        elif val == '19':
                            sprite = Banner2(tile_size,x,y,'graphics_4/Banner2/10.png')
                        elif val == '20':
                            sprite = Banner2(tile_size,x,y,'graphics_4/Banner2/11.png')
                        elif val == '21':
                            sprite = Banner2(tile_size,x,y,'graphics_4/Banner2/12.png')
                    sprite_group.add(sprite)         
        return sprite_group
    def run(self):
        # Run the entire game / Level
        # Decoration
        # Sky
        self.sky.draw(self.display_surface)
        #Cloud
        self.cloud_sprites.draw(self.display_surface)
        self.cloud_sprites.update(self.world_shift)
        # BG_Palms
        self.bg_palms_sprites.draw(self.display_surface)
        self.bg_palms_sprites.update(self.world_shift)
        # Terrain 
        self.terrain_sprites.draw(self.display_surface)
        self.terrain_sprites.update(self.world_shift)
        self.banner_sprites.draw(self.display_surface)
        self.banner_sprites.update(self.world_shift)
        # chest
        self.chest_sprites.update(self.world_shift)
        self.chest_sprites.draw(self.display_surface)
        # Crate 
        self.crate_sprites.draw(self.display_surface)
        self.crate_sprites.update(self.world_shift)
        # Grass
        self.grass_sprites.draw(self.display_surface)
        self.grass_sprites.update(self.world_shift)
        
        # Coins 
        self.coins_sprites.draw(self.display_surface)
        self.coins_sprites.update(self.world_shift)
        # FG_Palms
        self.fg_palms_sprites.draw(self.display_surface)
        self.fg_palms_sprites.update(self.world_shift)
        # Water
        self.water.draw(self.display_surface, self.world_shift)
