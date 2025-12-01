class Board:

    def __init__(self, n=8):
        self.n = n
        self.queens = [] 


    def place(self, row, col):
        if not self.is_safe(row, col):
            raise ValueError(f"Niebezpieczny ruch: ({row}, {col})")
        self.queens.append((row, col))

    def remove(self, row, col):
        try:
            self.queens.remove((row, col))
        except ValueError:
            pass 

    def is_safe(self, row, col):
        for qr, qc in self.queens:
            if qr == row or qc == col:
                return False

            if abs(qr - row) == abs(qc - col):
                return False
        return True

    def _solve_from_row(self, row):
        if row == self.n:
            return 1

        solutions = 0
        for col in range(self.n):
            if self.is_safe(row, col):
                self.place(row, col)
                solutions += self._solve_from_row(row + 1)
                self.remove(row, col)
        return solutions

    def solve(self):
        self.queens.clear()
        return self._solve_from_row(0)


    def __str__(self):
        queens_set = set(self.queens)
        rows = []
        for r in range(self.n):
            row_cells = []
            for c in range(self.n):
                row_cells.append('Q' if (r, c) in queens_set else '.')
            rows.append(' '.join(row_cells))
        return '\n'.join(rows)

    def __repr__(self):
        return f"Board(n={self.n}, queens={self.queens})"

    def __len__(self):
        return len(self.queens)

    def __iter__(self):
        yield from self.queens

    def __contains__(self, pos):
        return pos in self.queens
