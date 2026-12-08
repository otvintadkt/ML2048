from config import TABLE_SIZE
from cpp_2048 import Game
from Model.model import V1
import torch
import matplotlib.pyplot as plt
import time

model = V1(4)
optimizer = torch.optim.Adam(model.parameters(), lr=1e-4)
scores = []
sum_scores = 0

gamma = 0.99
avg_len = 100
best_score = 0
start_time = time.time()
for e in range(25_000):
	rewards = []
	log_probs = []
	entropies = []
	game = Game(TABLE_SIZE)

	while not game.is_game_over():
		prev_score = game.get_score()
		table_t = torch.tensor(game.get_table(), dtype=torch.float32).flatten()
		eq_table_t = torch.tensor(game.get_eq_list(), dtype=torch.float32).flatten()
		dif_table_t = torch.tensor(game.get_dif_table(), dtype=torch.float32).flatten()
		cnt_empty: float = game.get_empty_cells_share()
		table_t = torch.cat([table_t, eq_table_t, dif_table_t, torch.tensor([cnt_empty,], dtype=torch.float32)], dim=0).flatten()
		valid_t = torch.tensor(game.get_valid_moves(), dtype=torch.float32).flatten()

		probability: torch.Tensor = model(table_t, valid_t)

		distribution = torch.distributions.Categorical(probs=probability)
		chosen_move = distribution.sample()
		log_prob = distribution.log_prob(chosen_move)
		game.make_move(chosen_move.item())

		score = game.get_score()
		reward = score - prev_score

		log_probs.append(log_prob)
		entropies.append(distribution.entropy())
		rewards.append(reward)

	returns = []
	G = 0
	for r in reversed(rewards):
		G = r + gamma * G
		returns.append(G)
	returns.reverse()
	returns = torch.tensor(returns, dtype=torch.float32)
	returns = (returns - returns.mean()) / (returns.std() + 1e-8)

	loss = 0
	for log_prob, G, entropy in zip(log_probs, returns, entropies):
		loss += -log_prob * G - 0.04 * entropy

	optimizer.zero_grad()
	loss.backward()
	optimizer.step()

	sum_scores += game.get_score()
	if (e + 1) % avg_len == 0:
		avg_score = sum_scores / avg_len
		scores.append(avg_score)
		if avg_score > best_score:
			best_score = avg_score
			# torch.save(model.state_dict(), "../weights/v1_2048_best.pth")
		# torch.save(model.state_dict(), f"v1_2048_{e+1}_{avg_score:.2f}")
		print(f"ep: {e + 1}, avg{avg_len} score: {sum_scores / avg_len}, loss: {loss.item()}")
		sum_scores = 0

print(f"Time: {time.time() - start_time}")

plt.plot(scores)
plt.savefig("scores.png")
plt.savefig("../images/scores.png")
