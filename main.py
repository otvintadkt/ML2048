import game.game_cycle as game_cycle
from game.game_graphics import Window, run


def main():
	table_size = 4
	game = game_cycle.Game(table_size)
	window = Window(game)
	run()

if __name__ == "__main__":
	main()
