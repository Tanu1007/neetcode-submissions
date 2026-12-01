        
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        patterns = {}
        for word in wordList:
            for i in range(len(word)):
                tmp = word[:i]+"*"+word[i+1:]
                if tmp not in patterns:
                    patterns[tmp]=[]
                patterns[tmp].append(word)

        queue=deque([(beginWord,1)])
        visited = {beginWord}

        while queue:
            w,c = queue.popleft()
            if w==endWord:
                return c
            for i in range(len(w)):
                p = w[:i]+"*"+w[i+1:]
                for n in patterns.get(p,[]):
                    if n not in visited:
                        visited.add(n)
                    # visited[p]
                        queue.append((n,c+1))
                patterns[p] = []
        return 0
        