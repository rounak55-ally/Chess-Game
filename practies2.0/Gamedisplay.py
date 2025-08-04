from constantdimenstion import *
from Boardconsle import Board
from Dragged_piecce import Dragged
import pygame
class Game:
    def __init__(self):
        self.board = Board()
        self.dragge = Dragged()
    def Board_bg(self,surface):
        for row  in range(ROW):
            for col in range(COL):
                if (row + col )%2 == 0:
                    colour=(234,235,200)
                else:
                    colour=(119,154,88)
                
                rect=(col*SQUSIZE,row*SQUSIZE,SQUSIZE,SQUSIZE)
                pygame.draw.rect(surface,colour,rect)

    def Piece_bg(self,surface):
        board = self.board
        for row in range(ROW):
            for col in range(COL):
                if board.sqaure[row][col].has_piece():
                    piece = board.sqaure[row][col].piece

                    if piece is not self.dragge.piece:
                        piece.set_texture(size=80)
                        img = pygame.image.load(piece.texture)
                        img_center = (col*SQUSIZE+SQUSIZE/2,row*SQUSIZE+SQUSIZE/2)
                        piece.texture_rect=img.get_rect(center=img_center)
                        surface.blit(img,piece.texture_rect)
    
    def piece_move_bg(self,surface):
        if self.dragge.dragging:
            piece = self.dragge.piece
            for move in piece.moves:
                    colour='#C86466' if (move.final.row +move.final.col)%2==0 else '#C84646'
                    rect=(move.final.col*SQUSIZE,move.final.row*SQUSIZE,SQUSIZE,SQUSIZE)
                    pygame.draw.rect(surface,colour,rect)

    
                    