class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        patterns = defaultdict(list)
        wordList.append(beginWord)
        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i+1:]
                patterns[pattern].append(word)
        queue = deque([beginWord])
        visited = {beginWord}
        count = 1
        while queue:
            for _ in range(len(queue)):
                word = queue.popleft()
                if word==endWord:
                    return count
                for i in range(len(word)):
                    pattern = word[:i] + "*" + word[i+1:]
                    for neighbour in patterns[pattern]:
                        if neighbour not in visited:
                            visited.add(neighbour)
                            queue.append(neighbour)
            count+=1
        return 0