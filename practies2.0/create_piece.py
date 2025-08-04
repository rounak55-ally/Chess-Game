import os
class Piece:
    def __init__(self,name,colour,value,texture=None,rect_texture=None):
        self.name = name
        self.colour = colour
        value_sign = 1 if colour == 'white' else -1
        self.value = value*value_sign
        self.texture = texture
        self.rect_texture = rect_texture
        self.moves=[]
        self.set_texture()

    def set_texture(self,size = 80):
        self.texture = os.path.join(
            f'assets/images/imgs-{size}px/{self.colour}_{self.name}.png'
        )

    def add_move(self,move):
        self.moves.append(move)

class Pawn(Piece):
    def __init__(self,colour):
        self.dir = 1 if colour == 'white' else -1
        super().__init__('pawn', colour, 1)

class Knight(Piece):
    def __init__(self,colour):
        super().__init__('knight', colour, 3)

class Bishop(Piece):
    def __init__(self,colour):
        super().__init__('bishop', colour, 3.001)

class Rook(Piece):
    def __init__(self,colour):
        super().__init__('rook', colour, 5)

class King(Piece):
    def __init__(self,colour):
        super().__init__('king', colour, 10000)

class Queen(Piece):
    def __init__(self,colour):
        super().__init__('queen', colour, 9)






