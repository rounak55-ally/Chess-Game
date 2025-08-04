from constantdimenstion import *
from Squareallote import Square
from piececreated import Pawn,Rook,King,Knight,Bishop,Queen
from Valid_Move import Move
class Board:
    def __init__(self):
        self.square = [[0,0,0,0,0,0,0,0] for row in range(COL)]
        self.created_borad()
        self.created_piece1('white')
        self.created_piece1('black')

    def move(self,piece,move):
        initial  = move.initial
        final = move.final

        if isinstance(piece, Pawn):
            if initial.col != final.col and self.square[final.row][final.col].is_empty_square():
                # It's an en passant capture
                captured_pawn_row = initial.row
                self.square[captured_pawn_row][final.col].piece = None

        #console board move update
        self.square[initial.row][initial.col].piece = None
        self.square[final.row][final.col].piece = piece

        #move
        piece.moved = True
        #clear move
        piece.clear_moves()

        #set last move
        self.last_move = move

    def valid_move(self,piece,move):
        return move in piece.moves
    
    def is_in_check(self, colour):
            # 1. Find the king of this colour
            for row in range(8):
                for col in range(8):
                    square = self.square[row][col]
                    if square.has_piece():
                        piece = square.piece
                        if isinstance(piece, King) and piece.colour == colour:
                            king_square = Square(row, col)

            # 2. Check if any rival piece can move to the king's square
            for row in range(8):
                for col in range(8):
                    square = self.square[row][col]
                    if square.has_piece():
                        piece = square.piece
                        if piece.colour != colour:
                            self.caclulate_move(row, col, piece)
                            for move in piece.moves:
                                if move.final == king_square:
                                    return True  # King is in check
            return False

    def has_valid_moves(self, colour):
        for row in range(8):
            for col in range(8):
                square = self.square[row][col]
                if square.has_piece() and square.piece.colour == colour:
                    piece = square.piece
                    self.caclulate_move(row, col, piece)
                    original_moves = piece.moves[:]

                        # Try each move and see if it results in escaping check
                    for move in original_moves:
                        backup_initial = self.square[move.initial.row][move.initial.col].piece
                        backup_final = self.square[move.final.row][move.final.col].piece

                        # Make move temporarily
                        self.square[move.initial.row][move.initial.col].piece = None
                        self.square[move.final.row][move.final.col].piece = piece

                        in_check = self.is_in_check(colour)

                        # Undo move
                        self.square[move.initial.row][move.initial.col].piece = backup_initial
                        self.square[move.final.row][move.final.col].piece = backup_final

                        if not in_check:
                            return True  # At least one valid move found
        return False  # No valid escape → checkmate

    def created_borad(self):
        for row in range(ROW):
            for col in range(COL):
                self.square[row][col]=Square(row,col)

    def caclulate_move(self,row,col,piece):
        piece.moves=[]
        def knight_move():
            possible_move=[
                (row+2,col+1),
                (row+2,col-1),
                (row-2,col+1),
                (row-2,col-1),
                (row+1,col+2),
                (row+1,col-2),
                (row-1,col+2),
                (row-1,col-2)
            ]

            for valid_move in possible_move:
                valid_move_X,valid_move_Y=valid_move
                if Square.in_range(valid_move_X,valid_move_Y):
                    if self.square[valid_move_X][valid_move_Y].is_empty_or_rival_piece(piece.colour):
                        initial=Square(row,col)
                        finial=Square(valid_move_X,valid_move_Y)

                        move=Move(initial,finial)
                        piece.add_move(move)
        
        def king_move():
            possible_move=[
                (row+1,col+1),
                (row+1,col-1),
                (row-1,col+1),
                (row-1,col-1),
                (row,col+1),
                (row,col-1),
                (row-1,col),
                (row+1,col)
            ]
            for valid_move in possible_move:
                valid_move_X,valid_move_Y=valid_move
                if Square.in_range(valid_move_X,valid_move_Y):
                    if self.square[valid_move_X][valid_move_Y].is_empty_or_rival_piece(piece.colour):
                        initial=Square(row,col)
                        finial=Square(valid_move_X,valid_move_Y)

                        move=Move(initial,finial)
                        piece.add_move(move)
            
            if not piece.moved:
                # King-side castling
                rook_col = 7
                rook = self.square[row][rook_col].piece
                if isinstance(rook, Rook) and not rook.moved:
                    if all(self.square[row][c].is_empty_square() for c in [5,6]):
                        initial = Square(row, col)
                        final = Square(row, col + 2)
                        move = Move(initial, final)
                        piece.add_move(move)

                # Queen-side castling
                rook_col = 0
                rook = self.square[row][rook_col].piece
                if isinstance(rook, Rook) and not rook.moved:
                    if all(self.square[row][c].is_empty_square() for c in [1,2,3]):
                        initial = Square(row, col)
                        final = Square(row, col - 2)
                        move = Move(initial, final)
                        piece.add_move(move)

        def pawn_moves():
            piece.moves = []
            steps = 1 if piece.moved else 2
    
            # Forward moves
            for step in range(1, steps + 1):
                moved_row = row + piece.dir * step
                if Square.in_range(moved_row, col):
                    if self.square[moved_row][col].is_empty_square():
                        initial = Square(row, col)
                        final = Square(moved_row, col)
                        move = Move(initial, final)
                        piece.add_move(move)
                    else:
                        break  # Stop if there's a piece in front
                else:
                    break
            
            for diag_col in [col - 1, col + 1]:
                moved_row = row + piece.dir
                if Square.in_range(moved_row, diag_col):
                    if self.square[moved_row][diag_col].is_rival_piece(piece.colour):
                        initial = Square(row, col)
                        final = Square(moved_row, diag_col)
                        move = Move(initial, final)
                        piece.add_move(move)

            # En Passant
            r = row + piece.dir
            for c in [col - 1, col + 1]:
                if Square.in_range(r, c):
                    if self.square[row][c].has_piece():
                        side_piece = self.square[row][c].piece
                        if isinstance(side_piece, Pawn) and side_piece.colour != piece.colour:
                            if self.last_move and self.last_move.final == Square(row, c):
                                if abs(self.last_move.initial.row - self.last_move.final.row) == 2:
                                    initial = Square(row, col)
                                    final = Square(r, c)
                                    move = Move(initial, final)
                                    piece.add_move(move)


        def straightline_move(incrs):
            for incr in incrs:
                row_incr,col_incr = incr
                possible_row = row + row_incr
                possible_col = col + col_incr

                while True:
                    if Square.in_range(possible_row,possible_col):
                        if self.square[possible_row][possible_col].is_empty_square():
                            initial = Square(row, col)
                            finial = Square(possible_row, possible_col)
                            move = Move(initial, finial)
                            piece.add_move(move)
                            possible_row += row_incr
                            possible_col += col_incr

                        elif self.square[possible_row][possible_col].is_rival_piece(piece.colour):
                            initial = Square(row, col)
                            finial = Square(possible_row, possible_col)
                            move = Move(initial, finial)
                            piece.add_move(move)
                            break
                        else:
                            break
                    else:
                        break
        if isinstance(piece,Knight):
            knight_move()

        elif isinstance(piece,Pawn):
            pawn_moves()

        elif isinstance(piece,Bishop):
            straightline_move([
                (1,1),
                (1,-1),
                (-1,1),
                (-1,-1)
            ])

        elif isinstance(piece,Rook):
            straightline_move([
                (1,0),
                (0,-1),
                (-1,0),
                (0,1)
            ])

        elif isinstance(piece,Queen):
            straightline_move([
                (1,1),
                (1,-1),
                (-1,1),
                (-1,-1),
                (1,0),
                (0,-1),
                (-1,0),
                (0,1)
            ])
        
        elif isinstance(piece,King):
            king_move()

    def created_piece1(self,colour):
        row_pawn,row_other = (6,7) if colour == 'white' else (1,0)
        for col in range(COL):
            self.square[row_pawn][col] = Square(row_pawn,col,Pawn(colour))

        self.square[row_other][0] = Square(row_other,0,Rook(colour))
        self.square[row_other][7] = Square(row_other,7,Rook(colour))

        self.square[row_other][1] = Square(row_other,1,Knight(colour))
        self.square[row_other][6] = Square(row_other,6,Knight(colour))

        self.square[row_other][2] = Square(row_other,2,Bishop(colour))
        self.square[row_other][5] = Square(row_other,5,Bishop(colour))

        self.square[row_other][3] = Square(row_other,3,Queen(colour))
        self.square[row_other][4] = Square(row_other,4,King(colour))


        


        


        

    