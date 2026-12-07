import game.table as Table


class Game:
	_moves = {'r': 0, 'd': 1, 'l': 2, 'u': 3, 'R': 0, 'D': 1, 'L': 2, 'U': 3}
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

	def make_move_key_press(self, move: str) -> bool:
		move = self._moves[move]
		success: bool = False
		if move == 0:
			success = self._table.move_right()
		elif move == 1:
			success = self._table.move_down()
		elif move == 2:
			success = self._table.move_left()
		else:
			success = self._table.move_up()
		if not self._table.can_move():
			self.game_over = True
			return False
		if success:
			self._can_place_random = True
		else:
			print("Can't move in this direction. Try again")
			return False
		if self._can_place_random:
			self._table.random_place()
			self._can_place_random = False
		return True

	def get_score(self) -> int:
		return self._table.get_score()
