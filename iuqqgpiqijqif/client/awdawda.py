#подключення модулейs
import pygame
from random import randint
import socket
from threading import Thread
#созданя вікна
pygame.init()
window = pygame.display.set_mode((1300 , 600))
clock = pygame.time.Clock()
#пидключеня до сервера
desol=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
desol.connect(("192.168.0.107",8081))
sms = desol.recv(1024).decode()
w=sms.split(",")
w[0]
my_id = int(w[0])
my_x = int(w[1])
my_y = int(w[2])
my_radius = int(w[3])
#print(sms)
#print(w)
#создавання 
awf = pygame.image.load("gg.jpeg")
class Ball():
    def __init__(self , x , y , color , radius):
        self.x=x
        self.y=y
        self.radius=radius
        self.color=color
        self.rect = pygame.Rect(self.x,self.y,self.radius*2,self.radius*2)
#видрісовка мяча
    def risofka(self):
        pygame.draw.circle(window, self.color, (self.rect.x+self.radius,self.rect.y+self.radius), self.radius) 
    def risofka2(self):
        font = pygame.font.Font(None,30)
        pygame.draw.circle(window, self.color, (self.rect.x+self.radius,self.rect.y+self.radius), self.radius) 
        aajsjsassakskmjsa =font.render("hgf",1,(0,0,0))
        window.blit(aajsjsassakskmjsa,(self.rect.x+self.radius,self.rect.y+self.radius))
#пустий список   
a = []
for _ in range(2000):
    q = Ball (randint(-1000, 1000),randint(-1000,1000), 
              (randint(0,255),randint(0,255),randint(0,255)) , randint(-10,20))
    a.append(q)
    
lose = False
game = 1
#видрисофка мячя
ball = Ball(1300//2,300,(255,255,255), my_radius)
enemis = []
def w():
    global enemis,game
    while game:
        try:
            smg = desol.recv(1024).decode()
            #print(smg)

            aw = smg.strip("|").split("|")
            enemis = []
            for element in aw:
                re = element.split(",")

                if len(re) == 5:
                    star_wors_id = int(re[0])
                    star_wors_x = int(re[1])
                    star_wors_y = int(re[2])
                    star_wors_radius = int(re[3])
                    
                    enemis.append([star_wors_id,star_wors_x,star_wors_y,star_wors_radius])
            #print(aw)
        except:
            pass
Thread(target=w).start()



#БЕЗКИНЕЧНИЙ ЦИКЕЛ
while game:
    #управлиння

    for ev in pygame.event.get():
        if ev.type == pygame.QUIT:
            game= 0
            pygame.quit()

    if lose == False:
        window.fill((0,0,0))

        # for element in a:
        #     element.risofka()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
                for eda in a:
                    eda.rect.x += 5
                my_x -= 5
        if keys[pygame.K_d]:
                for eda in a:
                    eda.rect.x +=-5
                my_x += 5
        if keys[pygame.K_w]:
                for eda in a:
                    eda.rect.y += 5
                my_y -= 5
        if keys[pygame.K_s]:
                for eda in a:
                    eda.rect.y -= 5
                my_y += 5

        for element in a:
            if ball.rect.colliderect(element):
                ball.radius += 1
                a.remove(element)
            else:
                element.risofka()
 
        for enemi in enemis:
            #if enemi[0] == my
            sx = int((enemi[1] - my_x) + 1300//2)
            se = int((enemi[2] - my_y) + 600//2)
            d = Ball(sx,se,(255,255,255),enemi[3]  )
            d.risofka2() 
            if ball.rect.colliderect(d):
                if  ball.radius < d.radius:
                    #game = 
                    lose = True
                    window.blit(awf,(1300//2,300))
                    pygame.display.update()
                # else:
                #     if  ball.radius > d.radius:
                        
                    


        # game = 0
    #відрисофка
        ball.risofka2()
    #частата кадриф
        try:
            msg=(f"{my_id},{my_x},{my_y},{ball.radius},zhenya")
            desol.send(msg.encode())
        except:
                pass




    if lose == True:
        window.blit(awf,(1300//2,300))
        #window.fill((255,255,0))
        print(1)
    
    pygame.display.update()
    clock.tick(1000)

