import pygame 
from constantdimenstion import *
from Gamedisplay import Game
from Dragged_piecce import Dragged
import sys

class Main:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((LENGHT,BRETH))
        pygame.display.set_caption('CHESS')
        self.game = Game()
        self.dragge = Dragged()
        
    def Mainfunction(self):
        screen = self.screen
        game = self.game
        board = self.game.board
        dragge = self.game.dragge
        while True:
            game.Board_bg(screen)
            game.piece_move_bg(screen)
            game.Piece_bg(screen)
            if dragge.dragging:
                dragge.blit_dragged_piece(screen)
            

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    dragge.update_pos(event.pos)
                    dragge.MouseX,dragge.MouseY=event.pos
                    clicked_row = int(dragge.MouseY//SQUSIZE)
                    clicked_col = int(dragge.MouseX//SQUSIZE)
                    if board.sqaure[clicked_row][clicked_col].has_piece():
                        piece = board.sqaure[clicked_row][clicked_col].piece
                        board._calculate_move(clicked_row,clicked_col,piece)
                        dragge.initial_pos(event.pos)
                        dragge.dragged_piece(piece)
                        game.Board_bg(screen)
                        game.piece_move_bg(screen)
                        game.Piece_bg(screen)


                if event.type == pygame.MOUSEMOTION:
                    if dragge.dragging:
                        dragge.update_pos(event.pos)
                        game.Board_bg(screen)
                        game.piece_move_bg(screen)
                        game.Piece_bg(screen)
                        dragge.blit_dragged_piece(screen)


                if event.type == pygame.MOUSEBUTTONUP:
                    dragge.undragged_piece()

            pygame.display.update()

main = Main()
main.Mainfunction()

        
