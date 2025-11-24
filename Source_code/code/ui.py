import pygame
from setting import*

class UI:
    def __init__(self,surface):
        #Setup
        self.display_surf = surface
        
        #heath
        self.heath_bar = pygame.image.load('graphics_4/ui/health_bar.png').convert_alpha()
        self.heath_bar_topleft = (54,39)
        self.bar_max_width = 152#Về width thì max là 192,nhưng đó là kèm theo cả icon trái tim vào viền của thanh heathbar,nên cũng phải tự ước lượng
        self.bar_height = 4 #Về chiều cao thanh heathbar,ta sẽ cho là 4,vì height của file png = 64 bao gồm cả icon heath,nên để xác định rõ độ cao của heathbar cần vẽ thì tự ước lượng
        #coins 
        self.coins = pygame.image.load('graphics_4/ui/coin.png').convert_alpha()
        self.coins_rect = self.coins.get_rect(topleft = (25,61))#Khởi tạo 1 hình chữ nhật và đặt icon của coin ở góc trên bên trái
        self.font = pygame.font.Font('graphics_4/ui/ARCADEPI.TTF',32)
    def show_heathbar(self,current,full):
        self.display_surf.blit(self.heath_bar,(20,10))
        #current_bar_ratio = current / full #TÍnh giá trị % heathbar còn lại so với giá trị tối đa.Giả sử max heaht ta cho là 100 và 100 thì khi draw nó sẽ là max_wdith,nếu là current 50 max là 100 thì ta sẽ có 0.5,đem nhân với max_width sẽ cho ra thanh heathbar giảm 1 nữa
        current_bar_ratio = min(current / full, 1.0)
        current_bar_width = self.bar_max_width * current_bar_ratio#Để xác định độ dài thanh máu,ta sẽ lấy max_width * với giá trị đã tính
        heath_bar_rect = pygame.Rect(self.heath_bar_topleft,(current_bar_width,self.bar_height))#Toạ độ x là bar_topleft,dùng để xác định toạ độ cần vẽ,còn y sẽ đại diện cho kích thước sẽ vẽ
        pygame.draw.rect(self.display_surf,'#dc4949',heath_bar_rect)
    
    def show_coins(self,amount):
        self.display_surf.blit(self.coins,self.coins_rect)
        coin_amount_surf = self.font.render(str(amount),False,'#33323d')#Render font đã import,do dùng hàm render pygame nhận type string nên cần ép kiểu
        #Về vị trí,ta cần đặt nó ngang hàng với icon coin,nên toạ độ y sẽ là coins_rect.centery,về toạ độ x,ta cần đưa nó thục về bên phải màn hình
        coin_amount_rect = coin_amount_surf.get_rect(midleft =(self.coins_rect.right +4,self.coins_rect.centery))
        self.display_surf.blit(coin_amount_surf,coin_amount_rect)

        