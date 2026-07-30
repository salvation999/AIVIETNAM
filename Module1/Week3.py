import math

class Module:
    def __init__(self):
        self._data = None
    def forward(self):
        raise NotImplementedError("Forward method not implemented.")

class Softmax(Module):
    def __init__(self):
        super().__init__()
    def forward(self, data):
        sum_exp = sum(math.exp(x) for x in data)
        return [math.exp(x) / sum_exp for x in data]
    def __call__(self, data):
        return self.forward(data)

class softmax_stable(Module):
    def __init__(self):
        super().__init__()
    def forward(self, data):
        c = max(data)
        sum_exp = sum(math.exp(x - c) for x in data)
        return [math.exp(x - c) / sum_exp for x in data]
    def __call__(self, data):
        return self.forward(data)
