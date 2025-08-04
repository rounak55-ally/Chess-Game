import pygame
import sys
import os

LENGHT=800
WIDTH=800
ROW,COL=8,8
SQUSIZE=LENGHT//ROW


screen=pygame.display.set_mode((LENGHT,WIDTH))
pygame.display.set_caption('CHESS')

pygame.init()



def created_board():
    for row in range(ROW):
        for col in range(COL):
            if(row+col) % 2 == 0:
                colour = (234,235,200)
            else:
                colour = (119,154,88)
                    
                rect = (col * SQUSIZE,row *SQUSIZE,SQUSIZE,SQUSIZE)
                pygame.draw.rect(screen,colour,rect)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.update()



    



