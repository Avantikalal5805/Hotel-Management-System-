import pygame
import sys
pygame.init()
res = (1280, 720)
screen = pygame.display.set_mode(res)
pygame.display.set_caption('Hotel management software')

#colour rgb values
red = (204,0,0)
white = (255, 255, 255)
green = (0, 255, 0)
blue = (0, 0, 128)
black = (0,0,0)

width = screen.get_width()
height=screen.get_height()
bigfont = pygame.font.SysFont('Papyrus', 50)
smallfont = pygame.font.SysFont('Italic', 35)
text1 = smallfont.render('Overview', True, white)
text2 = smallfont.render('Booking', True, white)

#Strings for the welcome screen 
heading1= bigfont.render("Welcome to HOTEL TRANSYLVANIA",True,red)
heading2=smallfont.render("Made by:-",True,white)
heading3=smallfont.render("Please click above for booking purpose ",True,white)
heading4=smallfont.render("Click above for viewing our website ", True,white)
name1=smallfont.render("-->Avantika Lal",True,white)
name2=smallfont.render("-->Disha Parasu",True,white)
name3=smallfont.render("-->Suchetana Chowdhury",True, white)

while True:
    for ev in pygame.event.get():
        if ev.type == pygame.MOUSEBUTTONDOWN: # To register booking button click
            if width / 2 <= mouse[0] <= width / 2 + 140 and height / 2 <= mouse[1] <= height / 2 + 40:
                pygame.quit()
                import main
            elif width / 2 <= mouse[0] <= width / 2 + 140 and 500 <= mouse[1] <= 540:
                import screen2
    screen.fill((60, 25, 60))
    mouse = pygame.mouse.get_pos()
    if width/2<= mouse[0] <= 620+140 and height/2<= mouse[1] <= height / 2 + 40: # to change colour of button when hovering
        pygame.draw.rect(screen, green, [575, height/2, 200, 50])
    else:
        pygame.draw.rect(screen, black, [575, height / 2, 200, 50])
        
    if width/2<= mouse[0] <= 620+140 and 500<= mouse[1] <= 540: # to change colour of button when hovering
        pygame.draw.rect(screen, green, [575, 500, 200, 50])
    else:
        pygame.draw.rect(screen, black, [575, 500, 200, 50])

    screen.blit(text1, (620,515))     
    screen.blit(text2, (620,370))
    screen.blit(heading1, (110, 100))
    screen.blit(heading2, (600, 200))
    screen.blit(heading3, (480, 430))
    screen.blit(heading4, (480, 580))
    screen.blit(name1, (450, 250))
    screen.blit(name2, (450, 280))
    screen.blit(name3, (450, 310))
    pygame.display.update()
            

            



