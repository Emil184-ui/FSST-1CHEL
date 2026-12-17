import pygame

pygame.init()

 #Fenster
RESOLUTION= WIDTH ,HEIGHT =  (1024,768)  
fenster = pygame.display.set_mode(RESOLUTION)  

 #Player
w, h = 200, 200
player = pygame.Rect((WIDTH-w)//2 //2, (HEIGHT-h)//2, w, h) 


#Game loop
while True: 
    
    # Event handler
    for events in pygame.event.get():
        if events.type == pygame.QUIT:
            exit()
        
        #Rendern
        fenster.fill((255, 255 ,255))
        pygame.draw.rect(fenster, (0, 255, 200) ,player )
        pygame.display.flip()
        



    
       
        
                
        


