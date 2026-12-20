class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        temp = sorted(zip(position, speed), reverse=True)
        fleet = 0
        max_time = 0
        for pos, speed in temp:
            time = (target - pos) / speed
            if time > max_time:
                max_time = time
                fleet += 1
        return fleet

