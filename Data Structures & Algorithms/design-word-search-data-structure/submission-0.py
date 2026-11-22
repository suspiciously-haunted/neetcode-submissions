class Node:
    def __init__(self, value=None):
        self.value = value
        self.children = [None]*26
        self.endOfWord = False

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
        curr.endOfWord = True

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

class WordDictionary:

    def __init__(self):
        self.tree = PrefixTree()

    def addWord(self, word: str) -> None:
        self.tree.insert(word)
        return

    def search(self, word: str) -> bool:
        def dfs(curr, i):
            if i==len(word):
                return curr.endOfWord
            char = word[i]
            if char==".":
                for child in curr.children:
                    if child and dfs(child, i+1):
                        return True
                return False
            index = ord(char) - ord('a')
            if not curr.children[index]:
                return False
            return dfs(curr.children[index], i + 1)
        return dfs(self.tree.root, 0)




