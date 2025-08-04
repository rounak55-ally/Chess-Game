import random
from Valid_Move import Move
from Squareallote import Square

class SimpleAI:
    def __init__(self, board):
        self.board = board

    def get_all_valid_moves(self, colour):
        moves = []
        for row in range(8):
            for col in range(8):
                square = self.board.square[row][col]
                if square.has_piece() and square.piece.colour == colour:
                    piece = square.piece
                    self.board.caclulate_move(row, col, piece)
                    for move in piece.moves:
                        moves.append((piece, move))
        return moves

    def choose_move(self, colour):
        all_moves = self.get_all_valid_moves(colour)
        if all_moves:
            return random.choice(all_moves)
        return None, None
