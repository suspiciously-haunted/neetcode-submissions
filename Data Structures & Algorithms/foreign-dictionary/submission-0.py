class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        order = []
        graph = {c: [] for w in words for c in w}
        for i, w in enumerate(words):
            if i == 0:
                continue
            prev_w = words[i-1]
            k = 0
            while k < min(len(prev_w), len(w)):
                if prev_w[k] == w[k]:
                    k += 1
                else:
                    graph[prev_w[k]].append(w[k])
                    break
            if k == min(len(prev_w), len(w)) and len(prev_w) > len(w):
                return ""
        state = {}
        result = []
        def dfs(node):
            state[node] = 1
            for neighbor in graph[node]:
                if state.get(neighbor, 0) == 1:
                    return False
                if state.get(neighbor, 0) == 0:
                    if not dfs(neighbor):
                        return False
            state[node] = 2
            result.append(node)
            return True
        for node in graph:
            if state.get(node, 0) == 0:
                if not dfs(node):
                    return ""
        return "".join(reversed(result))