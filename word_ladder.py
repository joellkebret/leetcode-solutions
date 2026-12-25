from collections import deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        # we are trying to transform our begin word to end word
        # the challenge is we can only change one letter at a time
        # we need to return the shortest path start -> end, or 0 if we cant get to endword

        if endWord not in wordList: return 0

        # shortest path leads me to bfs, we want to initalize our q with beginword
        q = deque([beginWord])
        words = set(wordList)
        path = 0

        # what decision would we make to add something to the q
        # maybe add the first words with a letter in end word
        while q:
            # process one level at a time
            path +=1
            for i in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return path
                # we want to iterate over the word replacing each letter with a-z, if the words exists in wordlist, we can add it to the q and remove that word from our wordlist
                for j in range(len(word)):
                    for c in "abcdefghijklmnopqrstuvwxyz":
                        newWord = word[:j] + c + word[j+1:]
                        if newWord in words:
                            q.append(newWord)
                            words.remove(newWord)

        return 0


