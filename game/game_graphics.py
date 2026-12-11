import arcade
from pyglet.event import EVENT_HANDLE_STATE
from config import *
import game.game_cycle as game_cycle


def draw_square(x: int, y: int, h: int, color=arcade.color.VIOLET_BLUE):
	arcade.draw_lbwh_rectangle_filled(x, y, h, h, color)


def draw_table(table_size: int, table: list[list[int]]):
	for i in range(table_size):
		for j in range(table_size):
			draw_square(INDENT_X + j * (CELL_SIZE + CELL_INDENT),
			            INDENT_Y + (len(table) - i - 1) * (CELL_SIZE + CELL_INDENT),
			            CELL_SIZE, CELL_COLOR_DICT[table[i][j]])
	for i in range(table_size):
		for j in range(table_size):
			text = ""
			if table[i][j] != 0:
				text = str(1 << table[i][j])
			arcade.draw_text(text, INDENT_X + j * (CELL_SIZE + CELL_INDENT) + CELL_SIZE // 2,
			                 INDENT_Y + (len(table) - i - 1) * (
						                 CELL_SIZE + CELL_INDENT) + CELL_SIZE // 2 - FONT_SIZE * SOME_CONSTANT_FOR_TEXT_CENTERED_Y_PLACEMENT,
			                 TEXT_COLOR_DICT[table[i][j]],
			                 FONT_SIZE, anchor_x="center", anchor_y="baseline", bold=True)


class Window(arcade.Window):
	def __init__(self, game: game_cycle.Game):
		super().__init__(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)
		self._game = game
		self.table_size = self._game._table.n

	def on_draw(self) -> EVENT_HANDLE_STATE:
		self.clear()
		draw_table(self.table_size, self._game._table._table)

	def on_key_press(self, symbol: int, modifiers: int) -> EVENT_HANDLE_STATE:
		moves = {arcade.key.W: "U", arcade.key.A: "L", arcade.key.S: "D", arcade.key.D: "R"}
		move = moves.get(symbol, -1)
		if move != -1:
			self._game.make_move_key_press(move)


class Window2(arcade.Window):
	def __init__(self, table: list[list[int]]):
		super().__init__(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)
		self.table = table
		self.table_size = len(table)
	def on_draw(self):
		self.clear()
		draw_table(self.table_size, self.table)


def run():
	arcade.run()
