# Word Search
# https://leetcode.com/problems/word-search/description/
# Dec 24


"""
Idea:
- DFS where starts are seeded by word[0]
- track seen as tuple coordinates, cache a word_found with a start tuple and a state so we can reuse work.


NVM:
just backtrack normally, add yourself to seen set -> check your neighbours, then remove yourself so the next iteration can use you again 
cache does not work here because the seen set differs and is not an argument.

"""



from collections import deque
from functools import cache
class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        seen = set()

        def can_reach(coord, i):
            if i >= len(word):
                return False
            
            if board[coord[0]][coord[1]] == word[i]:
                if i == len(word) - 1:
                    return True
                
                for direction in directions:
                    new_0 = coord[0] + direction[0]
                    new_1 = coord[1] + direction[1]

                    new_coord = (new_0, new_1) 
                    if new_coord in seen or not (0 <= new_0 < len(board) and 0 <= new_1 < len(board[0])):
                        continue

                    seen.add(new_coord)

                    if can_reach(new_coord, i+1):
                        return True
            seen.remove(coord)
            return False

        for row in range(len(board)):
            for elm in range(len(board[row])):
                seen.add((row, elm))
                if can_reach((row, elm), 0):
                    return True
        return False

            
if __name__ == "__main__":
    s = Solution()
    print(s.exist([["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], "ABCCED"))