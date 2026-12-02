import arcade
from pyglet.event import EVENT_HANDLE_STATE
from game.config import WINDOW_TITLE, WINDOW_HEIGHT, WINDOW_WIDTH, CELL_SIZE, INDENT_X, INDENT_Y, CELL_INDENT


def draw_square(x: int, y: int, h: int, color=arcade.color.VIOLET_BLUE):
	arcade.draw_lbwh_rectangle_filled(x, y, h, h, color)


def draw_table(table_size: int, table: list[list[int]]):
	for i in range(table_size):
		for j in range(table_size):
			draw_square(INDENT_X + i * (CELL_SIZE + CELL_INDENT),
			            INDENT_Y + j * (CELL_SIZE + CELL_INDENT),
			            CELL_SIZE)
			text = ""
			if table[i][j] != 0:
				text = str(1 << table[i][j])
			arcade.draw_text(text, INDENT_X + i * (CELL_SIZE + CELL_INDENT) + CELL_SIZE // 2,
			                 INDENT_Y + (len(table) - j - 1) * (CELL_SIZE + CELL_INDENT) + CELL_SIZE // 2,
			                 arcade.color.RED,
			                 24, anchor_x="center", anchor_y="center")


class Window(arcade.Window):
	def __init__(self, table_size: int, table: list[list[int]]):
		super().__init__(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)
		self.table_size = table_size
		self._table = table

	def on_draw(self) -> EVENT_HANDLE_STATE:
		self.clear()
		draw_table(self.table_size, self._table)
