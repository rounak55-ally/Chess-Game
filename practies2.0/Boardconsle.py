from SquareQU import Square
from constantdimenstion import *
from create_piece import Pawn,King,Knight,Rook,Bishop,Queen
from move_piece import Move
class Board:
    def __init__(self):
        self.sqaure = [[0,0,0,0,0,0,0,0] for row in range(COL)]
        self._created_board()
        self._creted_piece('white')
        self._creted_piece('black')

    def _created_board(self):
        for row in range(ROW):
            for col in range(COL):
                self.sqaure[row][col] = Square(row,col)

    def _calculate_move(self,row ,col,piece):
        piece.moves=[]
        def knight_move():
            possible_move =[
                (row+2,col-1),
                (row+2,col+1),
                (row-2,col-1),
                (row-2,col+1),
                (row-1,col-2),
                (row-1,col+2),
                (row+1,col-2),
                (row+1,col+2)
            ]
            for move in possible_move:
                valid_row,valid_col=move
                if Square.in_range(valid_row,valid_col):
                    if self.sqaure[valid_row][valid_col].rival_or_empty_piece(piece.colour):
                        initial = Square(row,col)
                        final = Square(valid_row,valid_col)
                        move = Move(initial,final)
                        piece.add_move(move)
        
        def straight_move(possible_move):
            for move in possible_move:
                dir_row, dir_col = move
                valid_row = row + dir_row
                valid_col = col + dir_col
                while True:
                    if Square.in_range(valid_row, valid_col):
                        if self.sqaure[valid_row][valid_col].empty_sqaure():
                            initial = Square(row, col)
                            final = Square(valid_row, valid_col)
                            move = Move(initial, final)
                            piece.add_move(move)
                            valid_row += dir_row
                            valid_col += dir_col
                        elif self.sqaure[valid_row][valid_col].rival_piece(piece.colour):
                            initial = Square(row, col)
                            final = Square(valid_row, valid_col)
                            move = Move(initial, final)
                            piece.add_move(move)
                            break  # ✅ stop after capturing
                        else:
                            break  # blocked by same-colour piece
                    else:
                        break  # out of board

                     
        if isinstance(piece,Pawn):
            pass

        if isinstance(piece,Knight):
            knight_move()

        if isinstance(piece,Rook):
            straight_move(
                [
                    (1,0),
                    (0,1),
                    (-1,0),
                    (0,-1)
                ]
            )

        if isinstance(piece,Bishop):
            straight_move(
                [
                    (1,1),
                    (1,-1),
                    (-1,1),
                    (-1,-1)
                ]
            )

        if isinstance(piece,Queen):
            straight_move(
                [
                    (1,0),
                    (0,1),
                    (-1,0),
                    (0,-1),
                    (1,1),
                    (1,-1),
                    (-1,1),
                    (-1,-1)
                ]
            )

        if isinstance(piece,King):
            pass


    
    def _creted_piece(self,colour):
        pawn_row , other_piece = (6,7) if colour == 'white' else (1,0)
        for col in range(COL):
            self.sqaure[pawn_row][col] = Square(pawn_row,col,Pawn(colour))

        self.sqaure[other_piece][0] = Square(other_piece,0,Rook(colour))
        self.sqaure[other_piece][7] = Square(other_piece,7,Rook(colour))

        self.sqaure[other_piece][1] = Square(other_piece,1,Knight(colour))
        self.sqaure[other_piece][6] = Square(other_piece,6,Knight(colour))

        self.sqaure[other_piece][2] = Square(other_piece,2,Bishop(colour))
        self.sqaure[other_piece][5] = Square(other_piece,5,Bishop(colour))

        self.sqaure[other_piece][3] = Square(other_piece,3,Queen(colour))

        self.sqaure[other_piece][4] = Square(other_piece,4,King(colour))

        self.sqaure[4][4] = Square(4,4,Bishop(colour))


    