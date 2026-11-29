class Solution:
    def badSensor(self, sensor1: List[int], sensor2: List[int]) -> int:
        n = len(sensor1)
        i = 0

        # step 1: find first divergence 
        while i < n and sensor1[i] == sensor2[i]:
            i += 1

        # step 2: handle identical arrays
        if i == n:
            return -1

        # step 3: helper method
        def can_shift(source: List[int], target: List[int], i: int) -> bool:
            if source[i] == target[n-1]:
                return False
            for j in range(i, n-1):
                if source[j+1] != target[j]:
                    return False
            return True  

        # step 4: test
        first_faulty = can_shift(sensor2, sensor1, i)
        second_faulty = can_shift(sensor1, sensor2, i)

        # step 5: decide
        if first_faulty and not second_faulty:
            return 1
        if second_faulty and not first_faulty:
            return 2
        return -1