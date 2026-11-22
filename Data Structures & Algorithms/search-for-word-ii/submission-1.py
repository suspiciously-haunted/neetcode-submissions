class Node:
    def __init__(self, value=None):
        self.value = value
        self.children = [None]*26
        self.word = None

class PrefixTree:
    def __init__(self):
        self.root = Node()
    def insert(self, word: str) -> None:
        curr = self.root
        i = 0
        while i<len(word):
            index = ord(word[i]) - ord('a')
            if not curr.children[index]:
                curr.children[index] = Node(word[i])
            curr = curr.children[index]
            i+=1
        curr.word = word
    def search(self, word: str) -> bool:
        curr = self.root
        i = 0
        while i<len(word):
            index = ord(word[i]) - ord('a')
            if not curr.children[index]:
                return False
            curr = curr.children[index]
            i+=1
        return curr.endOfWord

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        row, col = len(board), len(board[0])
        def dfs(r, c, node):
            index = ord(board[r][c]) - ord('a')
            if node.children[index] is None:
                return
            node = node.children[index]
            if node.word:
                result.append(node.word)
                node.word = None
            seen.add((r, c))
            for dy, dx in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                ny, nx = dy+r, dx+c
                if (0 <= ny < row and 0 <= nx < col) and (ny, nx) not in seen:
                    dfs(ny, nx, node)
            seen.remove((r, c))
        result = []
        tree = PrefixTree()
        for word in words:
            tree.insert(word)
        for r in range(row):
            for c in range(col):
                seen = set()
                dfs(r, c, tree.root)
        return result
        