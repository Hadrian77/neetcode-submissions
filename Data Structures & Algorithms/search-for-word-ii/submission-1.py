class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = False


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        result = set()
        trie = TrieNode()

        for word in words:
            cur = trie
            for letter in word:
                if letter in cur.children:
                    cur = cur.children[letter]
                else:
                    cur.children[letter] = TrieNode()
                    cur = cur.children[letter]
            cur.word = word

        visited = set()
        cur = trie

        def dfs(cur,x,y,visited):
            
            if x < 0 or y < 0 or x > len(board) - 1 or y > len(board[x]) - 1:
                return 
            
            if board[x][y] not in cur.children or (x,y) in visited:
                return 
            
            cur = cur.children[board[x][y]]

           
            if cur.word:
                result.add(cur.word)
            
            
            
            visited.add((x ,y))
            dfs(cur,x - 1, y,visited)
            
            
            
            dfs(cur,x + 1, y,visited)
            
            
            
            dfs(cur,x, y - 1,visited)
            
            
            
            dfs(cur,x, y + 1,visited)
            visited.remove((x ,y))
            
            

        for x in range(len(board)):
            for y in range(len(board[x])):
                dfs(trie,x,y,visited)

        return list(result)


                    