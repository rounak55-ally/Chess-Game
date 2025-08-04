from constantdimenstion import *
import pygame
class Dragged:
    def __init__(self):
        self.MouseX = 0
        self.MouseY = 0
        self.initalX = 0
        self.initalY = 0
        self.piece = None
        self.dragging = False

    def blit_dragged_piece(self,surface):
        self.piece.set_texture(size=128)
        img = pygame.image.load(self.piece.texture)
        img_center = (self.MouseX,self.MouseY)
        self.piece.texture_rect=img.get_rect(center=img_center)
        surface.blit(img,self.piece.texture_rect)
    
    def update_pos(self,pos):
        self.MouseX , self.MouseY=pos

    def initial_pos(self,pos):
        self.initalX,self.initalY=(pos[0]//SQUSIZE,pos[1]//SQUSIZE)

    def dragged_piece(self,piece):
        self.piece = piece
        self.dragging = True

    def undragged_piece(self):
        self.piece = None
        self.dragging = False
