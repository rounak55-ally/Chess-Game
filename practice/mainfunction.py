import pygame
import sys
from constantdimenstion import *
from gamedisplay import Game
from Squareallote import Square
from Valid_Move import Move
from simple_ai import SimpleAI

class Main:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((LENGHT,WIDHT))
        pygame.display.set_caption('CHESS')
        self.game=Game()
        self.ai = SimpleAI(self.game.board)
        self.font = pygame.font.SysFont('Arial', 24)

        # self.dragger=Dragger()
        # self.board=Board()

    def mainloop(self):
        game=self.game
        screen = self.screen
        dragger=self.game.dragger
        borad = self.game.board
        while True:
            game.show_board(screen)
            game.show_move(screen)
            game.show_piece(screen)
            if dragger.dragged_piece:
                dragger.blit_dragged_piece(screen)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    dragger.mouseX,dragger.mouseY=(event.pos)
                    position_row=int(dragger.mouseY //SQUSIZE)
                    position_col=int(dragger.mouseX //SQUSIZE)
                    # print(position_row,position_col)

                    if borad.square[position_row][position_col].has_piece():
                        piece=borad.square[position_row][position_col].piece
                        borad.caclulate_move(position_row,position_col,piece)
                        if piece.colour == game.turn:
                            dragger.initial_postion(event.pos)
                            dragger.dragged_a_piece(piece)
                            game.show_board(screen)
                            game.show_move(screen)
                            game.show_piece(screen)
                            dragger.blit_dragged_piece(screen)

                if event.type == pygame.MOUSEMOTION:
                    if dragger.dragged_piece:
                        dragger.update_postion(event.pos)
                        game.show_board(screen)
                        game.show_move(screen)
                        game.show_piece(screen)
                        dragger.blit_dragged_piece(screen)


                if event.type == pygame.MOUSEBUTTONUP:
                    if dragger.piece:
                        dragger.piece.set_texture(size=80)
                        dragger.update_postion(event.pos)
                        released_row = int(dragger.mouseY // SQUSIZE)
                        released_col = int(dragger.mouseX // SQUSIZE)

                        # Create possible move
                        initial = Square(dragger.intialX, dragger.intialY)
                        final = Square(released_row, released_col)
                        move = Move(initial, final)

                        print(f"Trying to move from ({dragger.intialY}, {dragger.intialX}) to ({released_row}, {released_col})")
                        for m in dragger.piece.moves:
                            print(f"Valid move: ({m.initial.row}, {m.initial.col}) -> ({m.final.row}, {m.final.col})")

                        # Valid move?
                        if borad.valid_move(dragger.piece, move):
                            print("Valid move executed!")
                            borad.move(dragger.piece, move)

                            # Check for check or checkmate
                            enemy_colour = 'black' if game.turn == 'white' else 'white'
                            if borad.is_in_check(enemy_colour):
                                if not borad.has_valid_moves(enemy_colour):
                                    print(f"CHECKMATE! {game.turn.upper()} wins!")
                                    pygame.time.wait(3000)
                                    pygame.quit()
                                    sys.exit()
                                else:
                                    print(f"{enemy_colour.upper()} is in CHECK!")

                            game.next_turn()

                            # Let AI play if it's black's turn
                            if game.turn == 'black':
                                pygame.time.wait(500)  # Delay for realism
                                piece, move = self.ai.choose_move('black')
                                if piece and move:
                                    print(f"AI playing: {piece.name} from ({move.initial.row}, {move.initial.col}) to ({move.final.row}, {move.final.col})")
                                    self.game.board.move(piece, move)

                                    # Check for check or checkmate
                                    if self.game.board.is_in_check('white'):
                                        if not self.game.board.has_valid_moves('white'):
                                            print("CHECKMATE! Black wins!")
                                            pygame.time.wait(3000)
                                            pygame.quit()
                                            sys.exit()
                                        else:
                                            print("White is in CHECK!")

                                    game.next_turn()
                                else:
                                    print("AI found no valid moves!")
                                    if self.game.board.is_in_check('black'):
                                        if not self.game.board.has_valid_moves('black'):
                                            print("CHECKMATE! White wins!")
                                            pygame.time.wait(3000)
                                            pygame.quit()
                                            sys.exit()
                                    else:
                                        print("Stalemate! No valid moves for AI.")
                                        pygame.time.wait(3000)
                                        pygame.quit()
                                        sys.exit()

                    dragger.undragged_a_piece()
                    game.show_board(screen)
                    game.show_move(screen)
                    game.show_piece(screen)
                    pygame.display.update()
                
                pygame.display.update()

main=Main()
main.mainloop()
