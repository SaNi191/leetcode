# Spiral Matrix
# https://leetcode.com/problems/spiral-matrix/
# Dec 19
"""
Traverse with a set direction on (x, y). Keep a visited set of positions.
Every time "next" is in seen we change to the next direction. Do this until the "next" after switching directions is also seen.


Post Optimization:
- because spiral matrix is very predictable we can replace the seen set.
- instead we can use 4 bounds on the lw, rw, th, bh
- this can use the already utilized out_bounds!
"""

class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        seen = set()
        output = []

        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        cur = (0, 0)
        cur_direction = 0

        bounds = [0, len(matrix), 0, len(matrix[0]) ]


        def out_bounds(coord):
            return  bounds[0] > coord[0] or coord[0] >= bounds[1] or bounds[2] > coord[1] or coord[1] >= bounds[3]

        bound_updates = [(0, 1), (3, -1), (1, -1), (2, 1)]

        while True:
            # seen.add(cur)
            output.append(matrix[cur[0]][cur[1]])

            next_element = (cur[0] + directions[cur_direction][0], cur[1] + directions[cur_direction][1])

            if out_bounds(next_element):
                idx, delta = bound_updates[cur_direction]
                bounds[idx] += delta

                cur_direction = (cur_direction + 1) % 4
                next_element = (cur[0] + directions[cur_direction][0], cur[1] + directions[cur_direction][1])
                    
                if out_bounds(next_element):
                    break

            cur = next_element

        return output

if __name__ == "__main__":
    s = Solution()
    print(s.spiralOrder([[1,2,3],[4,5,6],[7,8,9]]))

    matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
    print(s.spiralOrder(matrix))
                
                
