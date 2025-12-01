from board import Board

def solve(n=8):
    board = Board(n)
    return board.solve()


if __name__ == "__main__":
    print("solve(1) =", solve(1))  
    print("solve(2) =", solve(2)) 
    print("solve(3) =", solve(3))  
    print("solve(4) =", solve(4)) 
    print("solve(8) =", solve(8)) 
