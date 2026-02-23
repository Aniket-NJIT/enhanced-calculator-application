class Calculation:
    def __init__(self, a: float, b: float, op: str, result: float):
        self.a = a
        self.b = b
        self.op = op
        self.result = result

    def to_dict(self):
        return {'a': self.a, 'op': self.op, 'b': self.b, 'result': self.result}
