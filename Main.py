import pygame

pygame.init()

RESOLUTION = (1024,768)  # Breite, Hoehe in Pixel

fenster = pygame.display.set_mode(RESOLUTION)   

 #Player
player = pygame.Rect(0, 0, 100, 100)

#Game loop
while True: 
    
    # 1. Ereignisse: Wurde das Fenster geschlossen?
    for ereignis in pygame.event.get():
        if ereignis.type == pygame.QUIT:
            exit()
        
        #Rendern
        fenster.fill("white")
        pygame.draw.rect(fenster, (0, 255, 200) ,player )
        pygame.display.flip()
        



    
       
        
                
        


