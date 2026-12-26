
class Solution:
    def insertNewInterval(self, Intervals, newInterval):
        res = []
        i = 0
        n = len(Intervals)

        # Step 1: Add intervals before newInterval
        while i < n and Intervals[i][1] < newInterval[0]:
            res.append(Intervals[i])
            i += 1

        # Step 2: Merge overlapping intervals
        while i < n and Intervals[i][0] <= newInterval[1]:
            newInterval[0] = min(newInterval[0], Intervals[i][0])
            newInterval[1] = max(newInterval[1], Intervals[i][1])
            i += 1

        res.append(newInterval)

        # Step 3: Add remaining intervals
        while i < n:
            res.append(Intervals[i])
            i += 1

        return res
