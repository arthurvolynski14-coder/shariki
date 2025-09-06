import pygame
import random
import pygame.freetype
knopka_kartinka = pygame.image.load("PNG/UI/buttonGreen.png")
C4astota = 100
pygame.init()
pisatel = pygame.freetype.Font("lavash.ttf",72)
pisatel2 = pygame.freetype.Font("lavash.ttf",35)
class BPAG:
    def __init__(self):
        randomaizerX = random.randint(0,1000)
        self.CKOPOCTb_y = random.randint(1,3)
        self.CKOPOCTb_x = random.randint(-3,3)
        randomaizer = random.randint(sharik_rect.width - 20,sharik_rect.width + 20)
        self.rect = pygame.Rect([randomaizerX,0],[randomaizer,randomaizer])
        self.color = [random.randint(0,255),random.randint(0,255),random.randint(0,255)]
    def risovalka(self):
        pygame.draw.ellipse(okno,self.color,self.rect)
    def dvijuxa (self):
        self.rect.y = self.rect.y + self.CKOPOCTb_y
        self.rect.x = self.rect.x + self.CKOPOCTb_x
secundomer = 0
mode = 1
vragi = []
fps_time = pygame.time.Clock()
okno = pygame.display.set_mode([1000,1000])
sharik_rect = pygame.Rect([475,800],[100,100])
pramougolnik_Knopka_novichok = pygame.Rect([500,500],[222,39])
pramougolnik_Knopka_Cpednii = pygame.Rect([500,139],[222,39])
pramougolnik_Knopka_MACTEP = pygame.Rect([500,361,],[222,39])
a= 2
b =1 
while a > b:
    if mode == 1:
        if secundomer % C4astota == 0:
            vrag = BPAG()
            vragi.append(vrag)
        
        posicion = pygame.mouse.get_pos()
        
        sharik_rect.center = posicion
        
        for dostavalka in vragi:
            
            dostavalka.dvijuxa() 

            CTOLKHOVENIE = sharik_rect.colliderect(dostavalka.rect)
            if CTOLKHOVENIE == True:
                
                if sharik_rect.width > dostavalka.rect.width: 
                    sharik_rect.width = sharik_rect.width + 10
                    sharik_rect.height = sharik_rect.height + 10
                    vragi.remove(dostavalka)
                else:
                    mode = 0
    okno.fill([20,20,20])
    for dostavalka in vragi:
        dostavalka.risovalka()
    pygame.draw.ellipse(okno,[255,255,255],sharik_rect)
    if mode == 0:
        pisatel.render_to(okno,[400,200],"ВЫ СЛИЛИСЬ ",[255,0,0])
    if mode == 2:
        okno.blit(knopka_kartinka,pramougolnik_Knopka_novichok)
        okno.blit(knopka_kartinka,pramougolnik_Knopka_Cpednii)
        okno.blit(knopka_kartinka,pramougolnik_Knopka_MACTEP)
        pisatel2.render_to(okno,[pramougolnik_Knopka_novichok.x,pramougolnik_Knopka_novichok.y],"Новичок")
        pisatel2.render_to(okno,[pramougolnik_Knopka_Cpednii.x,pramougolnik_Knopka_Cpednii.y],"Средний")
        pisatel2.render_to(okno,[pramougolnik_Knopka_MACTEP.x,pramougolnik_Knopka_MACTEP.y],"Мастер")
    pygame.display.update()

    sobitiya =pygame.event.get()
    
    for dostavalka in sobitiya:
        if dostavalka.type == pygame.KEYDOWN:
            if dostavalka.key == pygame.K_ESCAPE and mode == 0:
                mode = 2
                sharik_rect.width = 100
                sharik_rect.height = 100
                vragi.clear()
        if dostavalka.type == pygame.MOUSEBUTTONDOWN:
            if pramougolnik_Knopka_novichok.collidepoint(dostavalka.pos) == True:
                mode = 1
                C4astota = 100
            if pramougolnik_Knopka_Cpednii.collidepoint(dostavalka.pos) == True:
                mode = 1
                C4astota = 50
            if pramougolnik_Knopka_MACTEP.collidepoint(dostavalka.pos) == True:
                mode = 1
                C4astota = 10
        if dostavalka.type == pygame.QUIT:
            b = 2
    secundomer = secundomer + 1
    fps_time.tick(100)
    