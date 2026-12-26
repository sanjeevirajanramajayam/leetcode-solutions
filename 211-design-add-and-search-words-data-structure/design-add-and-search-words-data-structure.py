class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isEnd = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):
        curr = self.root
        for ch in word:
            if curr.children[ord(ch) - 97] is None:
                curr.children[ord(ch) - 97] = TrieNode()
            curr = curr.children[ord(ch) - 97]
        curr.isEnd = True
    

class WordDictionary:

    def __init__(self):
        self.trie = Trie()

    def addWord(self, word: str) -> None:
        self.trie.insert(word)

    def search(self, word: str) -> bool:
        curr = self.trie.root
        for i, ch in enumerate(word):
            if ch == '.':
                for ch in range(97, 97+26):
                    # print(chr(ch))
                    if curr.children[ch - 97] is not None:
                        if self.dfs(i + 1, curr.children[ch - 97], word):
                            return True
                return False
            elif curr.children[ord(ch) - 97] is None:
                return False 
            else:
                curr = curr.children[ord(ch) - 97] 
        return curr.isEnd
    
    def dfs(self, i, curr, word):
        # print(i, curr, word)
        if i == len(word) and curr.isEnd:
            return True
        elif i == len(word):
            return False
        # if curr and word[i] != '.':
            # print("word[i]",curr.children[ord(word[i]) - 97])

        if word[i] == '.':
            for ch in range(97, 97+26):
                # print(ch - 97)
                if curr.children[ch - 97] is not None:
                    if self.dfs(i + 1, curr.children[ch - 97], word):
                        return True
        elif curr.children[ord(word[i]) - 97] is None:
            return False
        else:
            return self.dfs(i + 1, curr.children[ord(word[i]) - 97], word)
        return False


# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)