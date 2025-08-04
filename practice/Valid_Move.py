class Move:
    def __init__(self,initial,final):
        self.initial=initial
        self.final=final
    
    def __str__(self):
        s = ''
        s+=f'({self.initial.col},{self.initial.col})'
        s+=f'({self.final.col},{self.final.col})'
        return s
    
    def __eq__(self, other):
        return isinstance(other, Move) and self.initial == other.initial and self.final == other.final

