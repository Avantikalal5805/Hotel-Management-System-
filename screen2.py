import pygame
import sys
pygame.init()
res = (1280, 720)
screen = pygame.display.set_mode(res)
pygame.display.set_caption('Hotel management software')

#colour rgb values
light_blue = (153, 255, 255)
red = (204,0,0)
violet = (51, 0, 102)
yellow = (255, 255, 0)
white = (255, 255, 255)
green = (0, 255, 0)
blue = (0, 0, 128)
black = (0,0,0)

width = screen.get_width()
height=screen.get_height()
biggerfont = pygame.font.SysFont('Papyrus', 50)
bigfont = pygame.font.SysFont('Times Roman', 40)
smallfont = pygame.font.SysFont('Italic', 35)

heading = biggerfont.render('HOTEL TRANSYLVANIA Welcomes You!', True, black)
sub1 = smallfont.render('Booking', True, green)
sub2 = smallfont.render('EXIT', True, red)
display1 = bigfont.render('---All Rooms Available---', True, red)
display2 = bigfont.render('Restaurant Menu', True, red)
display3 = bigfont.render('Facilities being offered: ', True, red)
content1 = smallfont.render('//-Non- A.C., King-sized bed', True, blue)
content2 = smallfont.render('//-A.C., King-sized bed, balcony', True, blue)
content3 = smallfont.render('//-Honeymoon Suite, minibar, balcony, Queen-sized bed',True, blue)
content4 = smallfont.render('//-Suite, balcony, king sized bed', True, blue)
content5 = smallfont.render('//-Hostel type, study table, 2 single beds', True, blue)

content6 = smallfont.render('Pure Vegetarian restaurant with', True, blue)
content7 = smallfont.render('a wide variety of options!!', True, blue)

while True:
    for ev in pygame.event.get():
        if ev.type == pygame.MOUSEBUTTONDOWN: # To register booking button click
            if 900<= mouse[0] <= 1100 and height / 2 <= mouse[1] <= height / 2 + 40:
                pygame.quit()
                import main
            elif 900<= mouse[0] <= 1090 and 540<= mouse[1] <= 580:
                pygame.quit()
                
    screen.fill(light_blue)
    mouse = pygame.mouse.get_pos()
    if 900<= mouse[0] <= 1120 and height/2<= mouse[1] <= height / 2 + 40: # to change colour of button when hovering
        pygame.draw.rect(screen, red, [920, height/2, 200, 50])
    else:
        pygame.draw.rect(screen, black, [920, height / 2, 200, 50])
    if 900<= mouse[0] <= 1090 and 540<= mouse[1] <= 580: # to change colour of button when hovering
        pygame.draw.rect(screen, white, [950, 540, 150, 50])
    else:
        pygame.draw.rect(screen, black, [950, 540, 150, 50])
  
    screen.blit(heading, (100,100))
    screen.blit(sub1, (970,370))
    screen.blit(sub2, (990, 550))
    screen.blit(display1, (400, 200))
    screen.blit(display2, (450,550))
    screen.blit(display3, (200, 280))
    screen.blit(content1, (170, 340))
    screen.blit(content2, (170, 380))
    screen.blit(content3, (170, 420))
    screen.blit(content4, (170, 460))
    screen.blit(content5, (170, 500))
    screen.blit(content6, (400, 610))
    screen.blit(content7, (430, 640))
    pygame.display.update()
                         
