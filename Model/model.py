import torch
from torch import nn


class V1(nn.Module):
	def __init__(self, table_side: int):
		super().__init__()
		self.net = nn.Sequential(
			nn.Linear(table_side * table_side + table_side * (table_side - 1) * 4 + 1 + 2 * (table_side - 1) * (table_side - 1), 256),
			nn.ReLU(),
			nn.Linear(256, 128),
			nn.ReLU(),
			nn.Linear(128, 4)
		)

	def forward(self, table: torch.Tensor, valid):
		logits = self.net(table)
		logits = logits.masked_fill(valid == False, -1000000000000000000)
		probability = torch.nn.functional.softmax(logits, dim=-1)
		return probability
