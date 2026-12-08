class MedianFinder:
    def __init__(self):
        self.nums = []

    def addNum(self, num: int) -> None:
        self.nums.append(num)

    def findMedian(self) -> float:
        if not self.nums:
            return 0.0

        sorted_nums = sorted(self.nums)
        n = len(sorted_nums)

        if n % 2 == 1:
            return float(sorted_nums[n // 2])

        a = sorted_nums[n // 2 - 1]
        b = sorted_nums[n // 2]

        return (a + b) / 2.0