import game.table as Table


class Game:
	_moves = {'r': 0, 'd': 1, 'l': 2, 'u': 3, 'R': 0, 'D': 1, 'L': 2, 'U': 3}
	_moves_auto = ['r', 'd', 'l', 'u']

	def __init__(self, table_size: int):
		self._table = Table.Table(table_size)
		self._moves_id = 0
		self._can_place_random = True
		self.game_over = False

	def make_move(self) -> bool:
		if not self._table.can_move():
			return False
		if self._can_place_random:
			self._table.random_place()
			self._can_place_random = False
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
		print(self._table)
		if success:
			self._can_place_random = True
			self._moves_id = 0
			return True
		else:
			print("Can't move in this direction. Try again")
			self._moves_id += 1
			return False
