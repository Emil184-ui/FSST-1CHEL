import pygame

pygame.init()

RESOLUTION = (1024,768)  # Breite, Hoehe in Pixel

fenster = pygame.display.set_mode(RESOLUTION)   

<<<<<<< HEAD
 #Player
player = pygame.Rect(0, 0, 100, 100)

#Game loop
while True: 
    
=======
while True: 
>>>>>>> 4bf4285e125a43363d68e66c68d8ba34af382a33
    # 1. Ereignisse: Wurde das Fenster geschlossen?
    for ereignis in pygame.event.get():
        if ereignis.type == pygame.QUIT:
            exit()
<<<<<<< HEAD
        
        #Rendern
        fenster.fill("white")
        pygame.draw.rect(fenster, (0, 255, 200) ,player )
        pygame.display.flip()
        

=======
        fenster.fill("yellow")
>>>>>>> 4bf4285e125a43363d68e66c68d8ba34af382a33


    
       
        
                
        


