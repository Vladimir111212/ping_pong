import pygame
pygame.init()

class GameSprite(pygame.sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, height, weight):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(player_image), (height, weight))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x       
        self.rect.y = player_y
    def reset(self):
        my_win.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):         #Класс игрок
    def update1(self):
        if key_press[pygame.K_w] and self.rect.y > -5:
            self.rect.y -= self.speed
        if key_press[pygame.K_s] and self.rect.y < 650:
            self.rect.y += self.speed
    def update2(self):
        key_press = pygame.key.get_pressed()
        if key_press[pygame.K_UP] and self.rect.y > -5:
            self.rect.y -= self.speed
        if key_press[pygame.K_DOWN] and self.rect.y < 650:
            self.rect.y += self.speed

class Ball(GameSprite):
    def __init__(self, player_image, player_x, player_y, player_speed, player_speed_y, height, weight):
        super().__init__(player_image, player_x, player_y, player_speed, height, weight)
        self.speed_y = player_speed_y
    def update(self):
        global lost1
        global lost2
        global window
        global window2

        self.rect.x += self.speed
        self.rect.y += self.speed_y
        if self.rect.colliderect(rocket1.rect):
            self.speed *= -1
            bounse.play() #отскок
        if self.rect.colliderect(rocket2.rect):
            self.speed *= -1
            bounse.play() #отскок
        if self.rect.y < 0:
            self.speed_y *= -1
            bounse.play() #отскок
        if self.rect.y > 650:
            self.speed_y *= -1
            bounse.play()#отскок
        if self.rect.x > 650:
            lost1 += 1
            window = font.render(str(lost1), True, (255, 0, 0))
            self.rect.x = 330
            self.rect.y = 330
        if self.rect.x < 0:
            lost2 += 1
            window2 = font2.render(str(lost2), True, (255, 0, 0))
            self.rect.x = 330
            self.rect.y = 330


finish = False
lost1 = 0
lost2 = 0
my_win = pygame.display.set_mode((700, 700))
pygame.display.set_caption('Ping-pong')
back = (143, 200, 100)
pygame.mixer.music.load('noice.ogg') #Фоновая музыка
bounse = pygame.mixer.Sound('rebound.ogg') #! Звук отскока
win = pygame.mixer.Sound('win.ogg') #? Звук победы
font = pygame.font.Font(None, 80)
window = font.render(str(lost1), True, (255, 0, 0))
font1 = pygame.font.Font(None, 80)
window1 = font1.render('WIN PLAYER1', True, (255, 220, 6))
font2 = pygame.font.Font(None, 80)
window2 = font2.render(str(lost2), True, (255, 0, 0))
font4 = pygame.font.Font(None, 80)
window4 = font4.render('WIN PLAYER2', True, (255, 220, 6))
my_win.fill(back)
background = pygame.transform.scale(pygame.image.load('table.png'), (700, 700))



rocket1 = Player('rocket.png', 0, 350, 4, 50, 70)
rocket2 = Player('rocket.png', 650, 350, 4, 50, 70)
ball = Ball('ball.png', 330, 330, 3, 3, 50, 50)

clock = pygame.time.Clock()
game = True 

while game:
    key_press = pygame.key.get_pressed()

    if finish != True:
        my_win.blit(window1, (0, 0))
        my_win.blit(window4, (0, 0))

        my_win.blit(background, (0, 0))
        my_win.blit(window, (20, 20))
        my_win.blit(window2, (640, 20))
        rocket1.update1()
        rocket1.reset()
        rocket2.update2()
        rocket2.reset()
        ball.reset()
        ball.update() 

        if lost1 >= 5:
            finish = True
            font1 = pygame.font.Font(None, 80)
            window1 = font1.render('WIN PLAYER1', True, (255, 220, 6))
            my_win.blit(window1, (150, 350))
            pygame.mixer.music.stop()
            win.play()
            
        if lost2 >= 5:
            finish = True
            font4 = pygame.font.Font(None, 80)
            window4 = font4.render('WIN PLAYER2', True, (255, 220, 6))
            my_win.blit(window4, (150, 350))  
            pygame.mixer.music.stop()
            win.play()

    if finish == True:
        if key_press[pygame.K_r]:
            print('нажата')
            finish = False
            lost1 = 0
            lost2 = 0
            ball.rect.x = 330
            ball.rect.y = 330
    
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            game = False

    

    clock.tick(60)
    pygame.display.update()


