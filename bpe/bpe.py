import collections


class _Word:
    def __init__(self, word: str, count: int):
        self.count = count
        self._pairs = self._mk_all_pairs(word)

    @staticmethod
    def _mk_all_pairs(word: str) -> dict[str, int]:
        word = list(word)
        shift = 1
        all_pairs = list(word)
        current_pairs = word
        while shift < len(word):
            new_pairs = list(map(lambda p: ''.join(p), zip(current_pairs, word[shift:])))
            all_pairs += new_pairs
            current_pairs = new_pairs
            shift += 1
        return collections.Counter(all_pairs)

    def get_pairs(self):
        return self._pairs.keys()

    def get_pair_appearances(self, pair: str) -> int:
        return self._pairs[pair]

def bpe_encode(text: str) -> dict[str, int]:
    words = text.split()
    counts = collections.Counter(words)
    words = [_Word(w, counts[w]) for w in words]
    tokens = dict()
    for w in words:
        pairs = w.get_pairs()
        for p in pairs:
            tokens[p] = tokens.get(p, 0) + w.get_pair_appearances(p)
    return tokens