import string
from collections import defaultdict

VOCAB = string.ascii_lowercase

class PrefixTree:
    
    def __init__(self):
        self.root = self._node()

    def _node(self):
        return defaultdict(self._node)

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node[ch]
        node['#'] = '#'

    def search(self, word: str) -> bool:
        node = self._seek(word)
        # return node and len(node) == 0 → be very careful with that
        return node is not None and '#' in node

    def startsWith(self, prefix: str) -> bool:
        return self._seek(prefix) is not None
    
    def _seek(self, word: str):
        node = self.root
        for ch in word:
            if ch not in node:
                return None
            node = node[ch]
        return node
        