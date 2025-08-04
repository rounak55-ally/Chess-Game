class Square:
    def __init__(self,row,col,piece=None):
        self.row=row
        self.col=col
        self.piece=piece

    def __eq__(self, other):
        return isinstance(other, Square) and self.row == other.row and self.col == other.col


    def has_piece(self):
        return self.piece != None
    
    def is_empty_square(self):
        return not self.has_piece()
    
    def is_rival_piece(self,colour):
        return self.has_piece() and self.piece.colour != colour
    
    def is_empty_or_rival_piece(self,colour):
        return self.is_empty_square() or self.is_rival_piece(colour)
    
    @staticmethod
    def in_range(*args):
        for arg in args:
            if arg<0 or 7<arg:
                return False
        return True


    