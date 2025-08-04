class Square:
    def __init__(self,row,col,piece =None):
        self.row = row
        self.col = col
        self.piece = piece

    def has_piece(self):
        return self.piece != None
    
    def empty_sqaure(self):
        return not self.has_piece()
    
    def rival_piece(self,colour):
        return self.has_piece() and self.piece.colour != colour
    
    def rival_or_empty_piece(self,colour):
        return self.rival_piece(colour) or self.empty_sqaure()
    
    @staticmethod
    def in_range(*args):
        for arg in args:
            if arg < 0 or arg > 7:
                return False

        return True
        