class Square:
    def __init__(self,row,col,piece=None):
        self.row = row
        self.col = col
        self.piece = piece

    def has_piece(self):
        return self.piece != None
    
    def isempty(self):
        return not self.has_piece()
    
    def has_team_piece(self,colour):
        return self.has_piece() and self.piece.color == colour
    
    def has_rival_piece(self,colour):
        return self.has_piece() and self.piece.color != colour

    def isempty_or_rival(self,colour):
        return self.isempty() or self.has_rival_piece(colour)
    
    @staticmethod
    def in_range(*args):
        for arg in args:
            if arg < 0 or arg >7:
                return False
        return True
    
