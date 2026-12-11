from cpp_2048 import Game
import torch, time
from Model.model import V1
from config import TABLE_SIZE
import game.game_graphics as game_graphics
from game.game_graphics import Window2

best_weights_path = "Model/best_model_6300.pt"
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = V1(TABLE_SIZE).to(device)
model.load_state_dict(torch.load(best_weights_path)["model_state_dict"])

game = Game(TABLE_SIZE)
window = Window2(game.get_2d_table())

while not game.is_game_over():
	masks = game.get_valid_moves()
	tables = [
		game.get_table() +
		game.get_eq_list() +
		game.get_dif_table() +
		[game.get_empty_cells_share()]
	][0]
	masks_t = torch.tensor(masks, dtype=torch.float32, device=device)
	tables_t = torch.tensor(tables, dtype=torch.float32, device=device)

	probs: torch.Tensor = model(tables_t, masks_t)
	dist = torch.distributions.Categorical(probs=probs)
	chosen_move = dist.sample()
	game.make_move(int(chosen_move.item()))

	window.dispatch_events()
	window.clear()
	game_graphics.draw_table(TABLE_SIZE, game.get_2d_table())
	window.flip()

	print("ff")
	time.sleep(0.03)
time.sleep(15)
window.close()
