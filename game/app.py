import random
from config import *


class Table:
	def __init__(self, side_len: int):
		self.table = [[0 for i in range(side_len)] for j in range(side_len)]
		self.n = side_len

	def rotate90(self) -> None:
		self.table = [list(row) for row in zip(*self.table[::-1])]

	def rotate180(self) -> None:
		self.table = self.table[::-1]
		for row_index in range(self.n):
			self.table[row_index] = self.table[row_index][::-1]

	def rotate270(self) -> None:
		self.table = [list(row) for row in zip(*self.table)][::-1]

	def move_right(self) -> bool:
		is_setted = [[False for i in range(self.n)] for j in range(self.n)]
		changed = False
		for row_id in range(self.n):
			row = self.table[row_id]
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
		self.rotate180()
		changed = self.move_right()
		self.rotate180()
		return changed

	def move_up(self) -> bool:
		self.rotate90()
		changed = self.move_right()
		self.rotate270()
		return changed

	def move_down(self) -> bool:
		self.rotate270()
		changed = self.move_right()
		self.rotate90()
		return changed

	def random_place(self) -> bool:
		empty_cells: list[tuple[int, int]] = []
		for i in range(self.n):
			for j in range(self.n):
				if self.table[i][j] == 0:
					empty_cells.append((i, j))
		if len(empty_cells) == 0:
			return False
		cell = random.choice(empty_cells)
		r = random.randint(1, 10)
		if r == 1:
			self.table[cell[0]][cell[1]] = 2
		else:
			self.table[cell[0]][cell[1]] = 1
		return True

	def can_move(self) -> bool:
		for i in range(self.n):
			for j in range(self.n):
				if self.table[i][j] == 0:
					return True
		for i in range(self.n - 1):
			for j in range(self.n - 1):
				if self.table[i][j] == self.table[i][j + 1]:
					return True
				if self.table[i][j] == self.table[i + 1][j]:
					return True
		for j in range(self.n - 1):
			if self.table[self.n - 1][j] == self.table[self.n - 1][j + 1]:
				return True
			if self.table[j][self.n - 1] == self.table[j + 1][self.n - 1]:
				return True
		return False

	def __str__(self) -> str:
		output = ""
		ljust_val = 3
		for row in self.table:
			for power in row:
				if power == 0:
					output += "0".ljust(ljust_val)
				else:
					output += str(1 << power).ljust(ljust_val)
				output += " "
			output += "\n"
		return output


def main():
	table = Table(TABLE_SIZE)
	can_place_random = True
	moves_auto = ['r', 'd', 'l', 'u']
	id_moves_auto = 0
	while True:
		if not table.can_move():
			print("Game over!")
			break
		if can_place_random:
			table.random_place()
			can_place_random = False
		print(table)
		moves = {'r': 0, 'd': 1, 'l': 2, 'u': 3, 'R': 0, 'D': 1, 'L': 2, 'U': 3}

		move_str = moves_auto[id_moves_auto]
		# move_str: str = ""
		# while move_str not in moves.keys():
		# 	move_str = input()
		move = moves[move_str]
		success: bool = False
		if move == 0:
			success = table.move_right()
		elif move == 1:
			success = table.move_down()
		elif move == 2:
			success = table.move_left()
		else:
			success = table.move_up()
		if success:
			can_place_random = True
			id_moves_auto = 0
		else:
			print("Can't move in this direction. Try again")
			id_moves_auto += 1


if __name__ == "__main__":
	main()
