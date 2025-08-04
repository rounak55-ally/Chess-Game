from const import *
from square import Square
from piece import Pawn, Knight, Bishop, Rook, Queen, King
from move import Move
class Board:

    def __init__(self):
        self.squares=[[0,0,0,0,0,0,0,0] for col in range(COLS)]

        self._create()
        self._add_pieces('white')
        self._add_pieces('black')

    def calc_moves(self,piece,row,col):
        piece.moves=[]

        def knight_moves():
            #8 possible movves
            possible_move=[
                (row-2,col+1),
                (row-1,col+2),
                (row+1,col+2),
                (row+1,col-2),
                (row+2,col+1),
                (row+2,col-1),
                (row-1,col-2),
                (row-2,col-1)

            ]
            for possible_move in possible_move:
                possible_move_row,possible_move_col=possible_move
                if Square.in_range(possible_move_row,possible_move_col):
                    if self.squares[possible_move_row][possible_move_col].isempty_or_rival(piece.color):
                        #create Square of the move
                        initial = Square(row,col)
                        final = Square(possible_move_row,possible_move_col)
                        #append new valid move
                        move=Move(initial,final)
                        piece.add_move(move)
        
        def pawn_moves():
            piece.moves=[]
            step = 1 if piece.moved else 2
            start = row + piece.dir
            end = row +(piece.dir*(1+step))

            for moved_row in range(step,end,piece.dir):
                if Square.in_range(moved_row):
                    if self.squares[moved_row][col].isempty():
                        initial = Square(row,col)
                        final = Square(moved_row,col)

                        move = Move(initial,final)
                        piece.add_move(move)
                    else:
                        break
                else:
                    break


        
        if isinstance(piece,Pawn):
            pawn_moves()

        if isinstance(piece,Knight):
            knight_moves()

        if isinstance(piece,Bishop):
            pass

        if isinstance(piece,Rook):
            pass

        if isinstance(piece,Queen):
            pass

    def _create(self):
        for row in range(ROW):
            for col in range(COLS):
                self.squares[row][col] = Square(row,col)

    def _add_pieces(self,color):
        row_pawn ,row_other = (6,7) if color == 'white' else (1,0)
        
        # pawn
        for col in range(COLS):
            self.squares[row_pawn][col] = Square(row_pawn ,col, Pawn(color))

        #knights
        self.squares[row_other][1]=Square(row_other,1,Knight(color))
        self.squares[row_other][6]=Square(row_other,6,Knight(color))

        self.squares[row_other][2]=Square(row_other,2,Bishop(color))
        self.squares[row_other][5]=Square(row_other,5,Bishop(color))

        self.squares[row_other][0]=Square(row_other,0,Rook(color))
        self.squares[row_other][7]=Square(row_other,7,Rook(color))
 
        self.squares[row_other][3]=Square(row_other,3,Queen(color))

        self.squares[row_other][4]=Square(row_other,4,King(color))






