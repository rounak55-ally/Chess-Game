import pygame
from constantdimenstion import *
from boraddynamic import Board
from draggeing import Dragger
class Game:
    def __init__(self):
        self.board=Board()
        self.dragger=Dragger()
        self.turn = 'white'
        self.move_log = [] 

    def show_board(self,surface):
        for row in range(ROW):
            for col in range(COL):
                if (row+col)%2 == 0:
                    colour=(234,235,200)
                else:
                    colour=(119,154,88)

                rect=(col*SQUSIZE,row*SQUSIZE,SQUSIZE,SQUSIZE)
                pygame.draw.rect(surface,colour,rect)

    def show_piece(self,surface):
        for row in range(ROW):
            for col in range(COL):
                if self.board.square[row][col].has_piece():
                    piece=self.board.square[row][col].piece

                    if piece is not self.dragger.piece:
                        piece.set_texture()
                        img=pygame.image.load(piece.texture)
                        img_center=(col*SQUSIZE+SQUSIZE/2,row*SQUSIZE+SQUSIZE/2)
                        piece.texture_rect=img.get_rect(center=img_center)
                        surface.blit(img,piece.texture_rect)

    def show_move(self,surface):
        if self.dragger.dragged_piece:
            piece=self.dragger.piece

            for move in piece.moves:
                colour='#C86466' if (move.final.row +move.final.col)%2==0 else '#C84646'
                rect=(move.final.col*SQUSIZE,move.final.row*SQUSIZE,SQUSIZE,SQUSIZE)
                pygame.draw.rect(surface,colour,rect)
    
    def next_turn(self):
        self.turn = 'black' if self.turn == 'white' else 'white'



