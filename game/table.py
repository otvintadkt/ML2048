import random, copy


class Table:
	def __init__(self, side_len: int):
		self._table = [[0 for i in range(side_len)] for j in range(side_len)]
		self.n = side_len

	def _rotate90(self) -> None:
		self._table = [list(row) for row in zip(*self._table[::-1])]

	def _rotate180(self) -> None:
		self._table = self._table[::-1]
		for row_index in range(self.n):
			self._table[row_index] = self._table[row_index][::-1]

	def _rotate270(self) -> None:
		self._table = [list(row) for row in zip(*self._table)][::-1]

	def move_right(self) -> bool:
		is_setted = [[False] * self.n for _ in range(self.n)]
		changed = False
		for row_id in range(self.n):
			row = self._table[row_id]
			for col_id in range(self.n - 1, -1, -1):
				cur_col = col_id
				if row[cur_col] == 0:
					continue
				while cur_col < self.n - 1:
					if row[cur_col + 1] == 0:
						row[cur_col + 1] = row[cur_col]
						row[cur_col] = 0
						cur_col += 1
						changed = True
					elif row[cur_col + 1] == row[cur_col] and not is_setted[row_id][cur_col + 1]:
						is_setted[row_id][cur_col + 1] = True
						changed = True
						row[cur_col] = 0
						row[cur_col + 1] += 1
						break
					else:
						break
		return changed

	def move_left(self) -> bool:
		self._rotate180()
		changed = self.move_right()
		self._rotate180()
		return changed

	def move_up(self) -> bool:
		self._rotate90()
		changed = self.move_right()
		self._rotate270()
		return changed

	def move_down(self) -> bool:
		self._rotate270()
		changed = self.move_right()
		self._rotate90()
		return changed

	def random_place(self) -> bool:
		empty_cells: list[tuple[int, int]] = []
		for i in range(self.n):
			for j in range(self.n):
				if self._table[i][j] == 0:
					empty_cells.append((i, j))
		if len(empty_cells) == 0:
			return False
		cell = random.choice(empty_cells)
		r = random.randint(1, 10)
		if r == 1:
			self._table[cell[0]][cell[1]] = 2
		else:
			self._table[cell[0]][cell[1]] = 1
		return True

	def can_move(self) -> bool:
		for i in range(self.n):
			for j in range(self.n):
				if self._table[i][j] == 0:
					return True
		for i in range(self.n - 1):
			for j in range(self.n - 1):
				if self._table[i][j] == self._table[i][j + 1]:
					return True
				if self._table[i][j] == self._table[i + 1][j]:
					return True
		for j in range(self.n - 1):
			if self._table[self.n - 1][j] == self._table[self.n - 1][j + 1]:
				return True
			if self._table[j][self.n - 1] == self._table[j + 1][self.n - 1]:
				return True
		return False

	def can_move_right(self) -> bool:
		for i in range(self.n):
			for j in range(self.n - 1):
				if self._table[i][j] != 0 and (self._table[i][j + 1] == self._table[i][j] or self._table[i][j + 1] == 0):
					return True
		return False

	def can_move_left(self):
		backup = copy.deepcopy(self._table)
		self.move_left()
		if backup != self._table:
			self._table = copy.deepcopy(backup)
			return True
		return False

	def can_move_up(self):
		backup = copy.deepcopy(self._table)
		self.move_up()
		if backup != self._table:
			self._table = copy.deepcopy(backup)
			return True
		return False

	def can_move_down(self):
		backup = copy.deepcopy(self._table)
		self.move_down()
		if backup != self._table:
			self._table = copy.deepcopy(backup)
			return True
		return False

	def get_valid_moves(self) -> list[bool]:
		return [self.can_move_right(),
		        self.can_move_up(),
		        self.can_move_left(),
		        self.can_move_down()
		        ]

	def get_score(self) -> int:
		summa = 0
		for i in range(self.n):
			for j in range(self.n):
				if self._table[i][j] > 1:
					summa += (self._table[i][j] - 1) * (1 << (self._table[i][j] - 1))
		return summa

	def __str__(self) -> str:
		output = ""
		ljust_val = 3
		for row in self._table:
			for power in row:
				if power == 0:
					output += "0".ljust(ljust_val)
				else:
					output += str(1 << power).ljust(ljust_val)
				output += " "
			output += "\n"
		return output

	def get_table(self) -> list[list[int]]:
		return self._table

	def eq_list(self) -> list[bool]:
		l: list[bool] = []
		for i in range(self.n):
			for j in range(self.n - 1):
				l.append((self._table[i][j] != 0) and (self._table[i][j] == self._table[i][j + 1]))
		for i in range(self.n):
			for j in range(self.n - 1):
				l.append((self._table[j][i] != 0) and (self._table[j][i] == self._table[j + 1][i]))
		return l

	def cnt_empty(self) -> float:
		cnt_empty = 0
		for i in range(self.n):
			for j in range(self.n):
				cnt_empty += (self._table[i][j] == 0)
		return cnt_empty / (self.n * self.n)

