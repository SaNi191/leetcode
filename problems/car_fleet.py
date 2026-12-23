# Car Fleet
# Dec 22
# https://leetcode.com/problems/car-fleet/description/


"""
Idea:
- helper function (car_group, car) -> return whether car would catch up
- since the positions and speeds aren't sorted initially: we need to group them, then sort them
- zip the two lists together into n tuples (pos, speed), then sort the array of tuples to get all the cars lined up by starting position
    - sort also in reverse on the second index: so the slowest car of a start position is at the start.
    - note then that the slowest car in a car group is always the first car.

- traverse from back of the list: 
    - check for each car (saving the cur-group-start-car) to compare if you will overtake before or after target. If <= target for intersect, then dont add
    - only when you would not catch up: do you increment groups and set the new cur-group-start-car to cur

"""


class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        def catches(target_car, chase_car):
            target_time = (target - target_car[0])/target_car[1]
            chase_time = (target - chase_car[0])/chase_car[1]
            return True if target_time >= chase_time else False

        # first we produce the sorted tuple list
        cars = sorted([x for x in zip(position, speed)], key = lambda x: (x[0], -x[1]))

        car_groups = 1

        first_car_in_group = cars[-1]
        cur = len(cars) - 1
        while cur >= 0:
            if not catches(first_car_in_group, cars[cur]):
                car_groups += 1
                first_car_in_group = cars[cur]
            cur -= 1
        return car_groups




if __name__ == "__main__":
    s = Solution()
    print(s.carFleet(12, [10,8,0,5,3], [2,4,1,1,3]))