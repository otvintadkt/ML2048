from cpp_2048 import Game
import matplotlib.pyplot as plt
import torch, time, os
from datetime import datetime
from Model.model import V1
from config import TABLE_SIZE

gamma = 0.99
num_epochs = 5000
logging_num_epochs = 100
batch_size = 1024
best_weights_path = "Model/model_10k.pt"

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
state_dict = torch.load(best_weights_path, map_location=device)
old_w = state_dict["model_state_dict"]["net.0.weight"]

model = V1(TABLE_SIZE).to(device)

w = model.net[0].weight.data
w.zero_()
w[:, :old_w.shape[1]] = old_w

state_dict["model_state_dict"]["net.0.weight"] = w
model.load_state_dict(state_dict["model_state_dict"])

print(torch.load(best_weights_path, map_location=device)["best_score"])
optimizer = torch.optim.Adam(model.parameters(), lr=1e-4)
plt_scores = []
plt_loss = []
best_score = 0
sum_scores = 0

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
save_dir = os.path.join(f"run_{timestamp}")
os.makedirs(save_dir, exist_ok=True)
print(f"save_dir: {save_dir}")

start_time = time.time()
for e in range(num_epochs):
	all_states = [[] for _ in range(batch_size)]
	all_masks = [[] for _ in range(batch_size)]
	all_rewards = [[] for _ in range(batch_size)]
	all_moves = [[] for _ in range(batch_size)]
	games = [Game(TABLE_SIZE) for _ in range(batch_size)]
	active_games_ids = [i for i in range(batch_size)]
	with torch.no_grad():
		while active_games_ids:
			prev_scores = [games[i].get_score() for i in active_games_ids]

			masks = [games[i].get_valid_moves() for i in active_games_ids]
			tables = [
				games[i].get_table() +
				games[i].get_eq_list() +
				games[i].get_dif_table() +
				games[i].get_diag_dif_table() +
				[games[i].get_empty_cells_share()]
				for i in active_games_ids
			]

			masks_t = torch.tensor(masks, dtype=torch.float32, device=device)
			tables_t = torch.tensor(tables, dtype=torch.float32, device=device)

			probs: torch.Tensor = model(tables_t, masks_t)
			dist = torch.distributions.Categorical(probs=probs)
			chosen_moves = dist.sample()

			next_active_games = []
			moves_list = chosen_moves.tolist()
			for i, game_idx in enumerate(active_games_ids):
				move = moves_list[i]
				games[game_idx].make_move(move)
				reward = games[game_idx].get_score() - prev_scores[i]

				all_states[game_idx].append(tables[i])
				all_masks[game_idx].append(masks[i])
				all_moves[game_idx].append(move)
				all_rewards[game_idx].append(reward)

				if not games[game_idx].is_game_over():
					next_active_games.append(game_idx)

			active_games_ids = next_active_games

	lined_states = []
	lined_masks = []
	lined_moves = []
	all_returns = []

	for i in range(batch_size):
		R = 0.0
		returns = []
		for r in reversed(all_rewards[i]):
			R = r + gamma * R
			returns.append(R)
		returns.reverse()

		lined_masks.extend(all_masks[i])
		lined_moves.extend(all_moves[i])
		lined_states.extend(all_states[i])
		all_returns.extend(returns)

	states_t = torch.tensor(lined_states, dtype=torch.float32, device=device)
	moves_t = torch.tensor(lined_moves, dtype=torch.long, device=device)
	masks_t = torch.tensor(lined_masks, dtype=torch.float32, device=device)
	returns_t = torch.tensor(all_returns, dtype=torch.float32, device=device)
	returns_t = (returns_t - returns_t.mean()) / (returns_t.std() + 1e-9)

	optimizer.zero_grad()
	total_steps = len(returns_t)

	chunk_size = 1024
	for start in range(0, total_steps, chunk_size):
		end = start + chunk_size
		probs = model(states_t[start:end], masks_t[start:end])
		dist = torch.distributions.Categorical(probs=probs)

		log_probs = dist.log_prob(moves_t[start:end])
		entropies = dist.entropy()

		loss = (-log_probs * returns_t[start:end] - 0.03 * entropies).sum() / total_steps
		loss.backward()

	optimizer.step()

	sum_scores += sum(g.get_score() for g in games)
	if (e + 1) % logging_num_epochs == 0:
		avg_score = sum_scores / batch_size / logging_num_epochs
		sum_scores = 0
		plt_scores.append(avg_score)
		plt.plot(plt_scores)
		plt.savefig(f"{save_dir}/scores_part_{e + 1}_epochs.png")
		plt.clf()
		torch.save({
			'epoch': e + 1,
			'model_state_dict': model.state_dict(),
			'optimizer_state_dict': optimizer.state_dict(),
			'best_score': avg_score,
		}, f"{save_dir}/epochs_{e + 1}_score_{avg_score:.2f}_model.pt")
		if avg_score > best_score:
			best_score = avg_score
			torch.save({
				'epoch': e + 1,
				'model_state_dict': model.state_dict(),
				'optimizer_state_dict': optimizer.state_dict(),
				'best_score': best_score,
			}, f"{save_dir}/best_model.pt")

		print(f"ep: {e + 1}, avg_score: {avg_score:.2f}")
end_time = time.time()
print(f"Total time: {end_time - start_time}")
plt.plot(plt_scores)
plt.savefig(f"{save_dir}/scores_{num_epochs}_epochs.png")
plt.savefig(f"{save_dir}/scores_{num_epochs}_epochs.png")
