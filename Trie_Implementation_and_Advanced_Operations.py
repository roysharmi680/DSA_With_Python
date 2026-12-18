class Node:
    def __init__(self):
        self.links = {}
        self.cntEndWith = 0
        self.cntPrefix = 0


class Trie:
    def __init__(self):
        self.root = Node()

    def insert(self, word):
        node = self.root

        for ch in word:
            if ch not in node.links:
                node.links[ch] = Node()

            node = node.links[ch]
            node.cntPrefix += 1

        node.cntEndWith += 1

    def countWordsEqualTo(self, word):
        node = self.root

        for ch in word:
            if ch not in node.links:
                return 0

            node = node.links[ch]

        return node.cntEndWith

    def countWordsStartingWith(self, prefix):
        node = self.root

        for ch in prefix:
            if ch not in node.links:
                return 0

            node = node.links[ch]

        return node.cntPrefix

    def erase(self, word):
        if self.countWordsEqualTo(word) == 0:
            return

        node = self.root

        for ch in word:
            node = node.links[ch]
            node.cntPrefix -= 1

        node.cntEndWith -= 1