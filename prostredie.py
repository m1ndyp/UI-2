class ZenGarden:
    def __init__(self, width: int, height: int, stones):
        self.width = width
        self.height = height
        self.stones = set(stones)
        self.max_fitness = (self.width * self.height) - len(self.stones)
        self.perimeter_size = 2 * (self.width + self.height)
        self.max_genes = self.width + self.height + len(self.stones)

    @classmethod
    def load_from_file(cls, filename):
        try:
            with open(filename, "r") as f:
                lines = [line.strip() for line in f if line.strip() and not line.startswith("#")]
        except FileNotFoundError:
            raise FileNotFoundError(f"Chyba: subor '{filename}' neexistuje")
        if not lines:
            raise ValueError(f"Chyba: subor '{filename}' je prazdny") 
        first_line = lines[0].split()
        if len(first_line) != 2:
            raise ValueError(f"Chyba na riadku 1: Ocakavaju sa 2 rozmery (sirka vyska), najdene: '{lines[0]}'")
        try:
            width, height = int(first_line[0]), int(first_line[1])
        except ValueError:
            raise ValueError(f"Chyba na riadku 1: Rozmery musia byt cele cisla, zadane: '{lines[0]}'")
        if width <= 0 or height <= 0:
            raise ValueError(f"Chyba: Rozmery zahrady musia byt kladne cisla! Zadane: sirka={width}, vyska={height}")
        stones = set()
        for line_num, line in enumerate(lines[1:], start=2):
            parts = line.split()
            if len(parts) != 2:
                raise ValueError(f"Chyba na riadku {line_num}: Kamen musi mat 2 suradnice (riadok stlpec), zadane: '{line}'")
            try:
                r, c = int(parts[0]), int(parts[1])
            except ValueError:
                raise ValueError(f"Chyba na riadku {line_num}: Suradnice kamena musia byt cele cisla: '{line}'")
            if not (0 <= r < height and 0 <= c < width):
                raise ValueError(
                    f"Chyba na riadku {line_num}: Kamen [{r}, {c}] je mimo hranic zahrady (vyska: 0..{height-1}, sirka: 0..{width-1})!"
                )
            if (r, c) in stones:
                print(f"[VAROVANIE] Riadok {line_num}: Duplicitny kamen [{r}, {c}] bol ignorovany.")
            else:
                stones.add((r, c))
        if len(stones) >= width * height:
            raise ValueError("Chyba: Pocet kamenov pokryva celu plochu zahrady, nie je co hrabat!")
        return cls(width, height, list(stones))
    def create_empty_grid(self):
        grid = []

        for i in range(self.height):
            row = []
            for j in range(self.width):
                row.append(0)
            grid.append(row)

        for r, c in self.stones:
            grid[r][c] = -1
        return grid

    def print_grid(self, grid):
        for r, row in enumerate(grid):
            row_str = []
            for val in row:
                if val == -1:
                    row_str.append(" K")
                elif val == 0:
                    row_str.append(" .")
                else:
                    row_str.append(f"{val:2}")    
            print(f"{r:2} | " + " ".join(row_str))

    def get_perimeter_entry(self, index):
        idx = index % self.perimeter_size
        w = self.width
        h = self.height

        if idx < w:
            return 0, idx, 1, 0
        elif idx < w + h:
            row = idx - w
            return row, w - 1, 0, -1
        elif idx < 2*w + h:
            col = w - 1 - (idx - (w + h))
            return h - 1, col, -1, 0
        else:
            row = h - 1 - (idx - (2 * w + h))
            return row, 0, 0, 1

    def is_inside(self, rows, columns):
        return 0 <= rows < self.height and 0 <= columns < self.width

    def turn_left(self, dr, dc):
        return -dc, dr

    def turn_right(self, dr, dc):
        return dc, -dr

    def simulate(self, chromosome):
        grid = self.create_empty_grid()
        raked_count = 0
        stroke_id = 1

        for entry_idx, turn_pref in chromosome:
            row, col, dr, dc = self.get_perimeter_entry(entry_idx)

            if grid[row][col] != 0:
                continue

            trapped = False
            while True:
                grid[row][col] = stroke_id
                raked_count += 1

                next_row = row + dr
                next_col = col + dc

                if not self.is_inside(next_row, next_col):
                    stroke_id += 1
                    break

                if grid[next_row][next_col] == 0:
                    row, col = next_row, next_col
                    continue

                ldr, ldc = self.turn_left(dr, dc)
                left_row = row + ldr
                left_col = col + ldc
                left_free = self.is_inside(left_row, left_col) and (grid[left_row][left_col] == 0)

                rdr, rdc = self.turn_right(dr, dc)
                right_row = row + rdr
                right_col = col + rdc
                right_free = self.is_inside(right_row, right_col) and (grid[right_row][right_col] == 0)

                if left_free and right_free:
                    if turn_pref == 0:
                        dr, dc = ldr, ldc
                        row, col = left_row, left_col
                    else:
                        dr, dc = rdr, rdc
                        row, col = right_row, right_col
                elif left_free:
                    dr, dc = ldr, ldc
                    row, col = left_row, left_col
                elif right_free:
                    dr, dc = rdr, rdc
                    row, col = right_row, right_col
                else:
                    trapped = True
                    break
            if trapped:
                return raked_count, grid, True
        return raked_count, grid, False
