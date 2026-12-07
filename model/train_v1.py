import torch
from model import V1
from game.game_cycle import Game
from config import TABLE_SIZE
import matplotlib.pyplot as plt

model = V1(4)
optimizer = torch.optim.Adam(model.parameters(), lr=1e-4)
scores = []
sum_scores = 0

gamma = 0.99
avg_len = 1000
best_score = 0
for e in range(100_000):
	rewards = []
	log_probs = []
	entropies = []
	game = Game(TABLE_SIZE)

	while not game.game_over:
		prev_score = game.get_score()
		table_t = torch.tensor(game.get_table(), dtype=torch.float32).flatten()
		eq_table_t = torch.tensor(game.get_eq_list(), dtype=torch.float32).flatten()
		cnt_empty: float = game.get_cnt_empty()
		table_t = torch.cat([table_t, eq_table_t, torch.tensor([cnt_empty,], dtype=torch.float32)], dim=0).flatten()
		valid_t = torch.tensor(game.get_valid_moves(), dtype=torch.float32).flatten()

		probability: torch.Tensor = model(table_t, valid_t)

		distribution = torch.distributions.Categorical(probs=probability)
		chosen_move = distribution.sample()
		log_prob = distribution.log_prob(chosen_move)
		game.make_move_key_press(chosen_move.item())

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
		loss += -log_prob * G - 0.05 * entropy

	optimizer.zero_grad()
	loss.backward()
	optimizer.step()

	sum_scores += game.get_log_score()
	if (e + 1) % avg_len == 0:
		avg_score = sum_scores / avg_len
		scores.append(avg_score)
		if avg_score > best_score:
			best_score = avg_score
			torch.save(model.state_dict(), "../weights/v1_2048_best.pth")
		torch.save(model.state_dict(), f"v1_2048_{e+1}_{avg_score:.2f}")
		print(f"ep: {e + 1}, avg{avg_len} score: {sum_scores / avg_len}, loss: {loss.item()}")
		sum_scores = 0

plt.plot(scores)
plt.savefig("../images/scores.png")
