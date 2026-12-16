# Combination Sum
# https://leetcode.com/problems/combination-sum/description/
# Dec 9 


"""
Idea:
We want to avoid reprocessing seen sets
- need a way to store combinations in an order-agnostic way

General algorithm:
- begin with empty set to working list
- for every entry in the working list:
    - loop through all of combinations, adding the digit to the subsets
        - sum (lets define our own class that tells us the sum in O(1))
        - if sum == target, add to a answer set
            - add only if not in answer set already!
        - if sum > target, discard/ignore
        - otherwise add to new working list
        - note: we do not add entry to new working list (already been seen, prevents duplicates)

New python trick: dict unpacking 

a = {**b, 1: b[1] + 1} if we are adding a 1! O(k) though..

Or we store as a tuple (hashable)
- each digit in tuple represents the count of the associated value in candidate
- last digit is the running sum, allows us to skip recomputing each time
"""


target = 7
candidates = [2, 3, 6, 7]

def solution_naive(candidates, target):
    my_pos = {val:pos for pos, val in enumerate(candidates)}

    c_len = len(candidates)

    working_set = {(0,) * (c_len + 1)}

    answer_set = set()

    while working_set:
        next_set = set()
        for subset in working_set:
            for candidate in candidates:
                pos = my_pos[candidate]

                new = (*subset[:pos], subset[pos]+1, *subset[pos+1:c_len], subset[c_len] + candidate)
                if new[c_len] > target:
                    # discard if it exceeds
                    continue

                if new[c_len] == target:
                    answer_set.add(new[:-1])
                    # if reached target, move on, dont add to next iteration
                    continue

                # otherwise, the sum is less
                next_set.add(new)
            

        working_set = next_set

    converted_answer_set = [[cand for cand, count in zip(candidates, subset) for _ in range(count)] for subset in answer_set]


    return converted_answer_set

print(solution_naive(candidates, target))

# post-mortem:
"""
There is much to improve on here.

Firstly implementation wise, I produce a my_pos dict where I could have just enuemrated the candidates
Secondly, it would be better if I sorted the candidates, then produced all possible subsets containing candidates[i],
then appending those sets with all possible number of candidates[i+1], etc.
This would guarantee we dont encounter duplicates. And removes the need of complicated wiring using sets and tuples for deduplicating

The main problem with the current solution is that we still may consider many duplicated solutions on the way towards the final solution
Think 2,2,2,2,3 vs 3, 2, 2, 2, 2; we wouldn't detect the duplication until the very last value!

Thats what sorting method solves. However, even in addition to that, our solution would be poor because we do not consider parity
- meaning: if we had 101 with candidates [2, 4], we may take ages adding up to try to get 101, but at a glance we know there is no solution!
- this is why we want to cache can_reach!
"""




