#Create your own shooter

from pygame import *

from random import *

from time import time as timer

# mengatur window
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("Game? H4CK3ER")
background = transform.scale(image.load("galaxy.jpg"), (win_width, win_width))

# waktu-_-
clock = time.Clock()
FPS = 60

# mengatur backsoun horeg
mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()

fire_sound = mixer.Sound('fire.ogg')
# variable teks
lost = 0
score = 0

# variable rule (menang-kalah)
goal = 10
max_lost = 7

# font 
font.init()
font2 = font.Font(None, 36)

# teks menang-kalah
font1 = font.Font(None, 50)
win = font1.render('YOU WIN ALR', True, (46, 161, 253))
lose = font1.render('YOU LOSE GG EZ',True, (221, 10,3))

# class gamesprite
class GameSprite(sprite.Sprite):
    #class constructor
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        #Call for the class (Sprite) constructor:
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed

        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
        
    # metode reset untuk menggambar
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

# class player
class Player(GameSprite):
    # method untuk menggerakan player
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed

    def fire(self):
        #pass
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, 15, 20, -15)
        bullets.add(bullet)
# class musuh
class Enemy(GameSprite):
    # method untuk menggerakkan ufo
    def update(self):
        global lost
        self.rect.y += self.speed

        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width-80)
            self.rect.y = 0
            lost = lost + 1

# class bullet
class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()

# membuat grup peluru
bullets = sprite.Group()

# membuat mbg 
ship = Player('rocket.png', 5, win_height-100, 80, 100, 10)

monsters = sprite.Group()
for i in range(1, 6):
    monster = Enemy('buku.png', randint(80, win_width-80), -40, 80,50, randint(1, 5))
    monsters.add(monster)

asteroids = sprite.Group()
for i in range(1, 6):
    asteroid = Enemy('asteroid.png', randint(80, win_width-80), -40, 80,50, randint(1, 5))
    asteroids.add(asteroid)

    # membuat variable peluru
reload = False
num_fire = 0

# progam mbg
run = True
finish = False

while run:
    if not finish:
        window.blit(background, (0,0))

        # menampilkan teks pidato
        txt_lose = font2.render("Missed:" + str(lost), 1, (255, 255, 255))
        window.blit(txt_lose, (10, 50))

        # menampilkan text ajaib
        text = font2.render('Score:'+ str(score), 1, (255, 255, 255))
        window.blit(text, (10,20))

        # menambahkan sprite
        ship.reset()
        ship.update()

        monsters.draw(window)
        monsters.update()
        bullets.draw(window)
        bullets.update()

        asteroids.draw(window)
        asteroids.update()

        sprite.groupcollide(asteroids, bullets, True, True)

        collides = sprite.groupcollide(monsters, bullets, True, True)
        for c in collides:
            score += 1
            monster = Enemy('buku.png', randint(80, win_width-80), -40, 80,50, randint(1, 2))
            monsters.add(monster)

        # event/kondisi LOSE!!!
        if sprite.spritecollide(ship, monsters, False) or lost >= max_lost:
            window.blit(lose, (200, 200))
            finish = True

        # even/kondisi menang
        if score >= goal:
            finish = True
            window.blit(win, (200, 200))

        if reload == True:
            now_timer = timer()
            if now_timer - last_timer < 3:
                reload_teks = font2.render('Reload bang tunggu', 1, (255, 0, 0))
                window.blit(reload_teks, (260, 460))
            else:
                num_fire = 0
                reload = False
            

        
            
        
    # event
    for e in event.get():
        if e.type == QUIT:
            run = False
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire <   5 and reload == False:
                    num_fire += 1
                    fire_sound.play()
                    ship.fire()

                if num_fire >= 5 and reload == False:
                    last_timer = timer()
                    reload = True

    display.update()
    clock.tick(FPS)
