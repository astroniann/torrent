class Decoder:
    def __init__(self, data):
        self.data = data
        self.index = 0
    def decode(self):
        first = self.data[self.index:self.index+1]
        if first == b"i":
            return self._decode_init()
        raise ValueError('Unknown Type')

    def _decode_init(self):
        self.index = self.index + 1
        end = self.data.index(b'e', self.index)
        number = int(self.data[self.index:end])
        self.index = end + 1
        return number

print(Decoder(b'i42e').decode())