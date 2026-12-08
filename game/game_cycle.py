import copy
import math

import game.table as Table


class Game:
	_moves = {'r': 0, 'u': 1, 'l': 2, 'd': 3, 'R': 0, 'U': 1, 'L': 2, 'D': 3}
	_moves_auto = ['r', 'd', 'l', 'u']

	def __init__(self, table_size: int):
		self._table = Table.Table(table_size)
		self._table.random_place()
		self._moves_id = 0
		self._can_place_random = True
		self.game_over = False

	def make_move_auto(self) -> bool:
		move_str = self._moves_auto[self._moves_id]
		success: bool = False
		move = self._moves[move_str]
		if move == 0:
			success = self._table.move_right()
		elif move == 1:
			success = self._table.move_down()
		elif move == 2:
			success = self._table.move_left()
		else:
			success = self._table.move_up()
		if success:
			self._can_place_random = True
			self._moves_id = 0
		else:
			print("Can't move in this direction. Try again")
			self._moves_id += 1
			return False
		if not self._table.can_move():
			self.game_over = True
			return False
		if self._can_place_random:
			self._table.random_place()
			self._can_place_random = False
		return True

	def make_move(self, move: str | int) -> bool:
		if isinstance(move, str) and move in self._moves.keys():
			move = self._moves[move]
		elif isinstance(move, int) and 0 <= move < 4:
			pass
		else:
			return False
		success: bool = False
		if move == 0:
			success = self._table.move_right()
		elif move == 1:
			success = self._table.move_up()
		elif move == 2:
			success = self._table.move_left()
		else:
			success = self._table.move_down()
		if not self._table.can_move():
			self.game_over = True
			return False
		if success:
			self._can_place_random = True
		else:
			return False
		if self._can_place_random:
			self._table.random_place()
			self._can_place_random = False
		return True

	def get_score(self) -> int:
		return self._table.get_score()

	def get_log_score(self) -> float:
		if self.get_score() == 0:
			return 0.
		return math.log2(float(self.get_score()))

	def get_valid_moves(self) -> list[bool]:
		return self._table.get_valid_moves()

	def get_table(self) -> list[list[int]]:
		return self._table.get_table()

	def get_eq_list(self) -> list[bool]:
		return self._table.eq_list()

	def get_empty_cells_share(self) -> float:
		return self._table.cnt_empty()

	def get_power_table(self) -> list[list[int]]:
		t = self.get_table()
		t = copy.deepcopy(t)
		for i in range(self._table.n):
			for j in range(self._table.n):
				t[i][j] = (1 << t[i][j])
		return t

	def is_game_over(self) -> bool:
		return self.game_over
