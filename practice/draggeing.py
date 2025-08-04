import pygame
from constantdimenstion import *
class Dragger:
    def __init__(self):
        self.mouseX=0
        self.mouseY=0
        self.intialX=0
        self.intialY=0
        self.piece=None
        self.dragged_piece = False

    def blit_dragged_piece(self,surface):
        self.piece.set_texture(size=128)
        texture=self.piece.texture
        img=pygame.image.load(texture)
        img_center=(self.mouseX,self.mouseY)
        self.piece.texture_rect = img.get_rect(center=img_center)
        surface.blit(img,self.piece.texture_rect)

    def update_postion(self,pos):
        self.mouseX,self.mouseY=pos

    def initial_postion(self,pos):
        self.intialX = int(pos[1] // SQUSIZE)
        self.intialY = int(pos[0] // SQUSIZE)

    def dragged_a_piece(self,piece):
        self.piece=piece
        self.dragged_piece=True

    def undragged_a_piece(self):
        self.piece = None
        self.dragged_piece = False    