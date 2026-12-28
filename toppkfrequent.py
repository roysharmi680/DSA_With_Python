
class Solution:
    def topKFrequent(self, nums, k):
        freq = {}

        # Step 1: Count frequency
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        # Step 2: Create buckets
        buckets = [[] for _ in range(len(nums) + 1)]

        # Step 3: Put numbers into frequency buckets
        for num, count in freq.items():
            buckets[count].append(num)

        # Step 4: Collect k most frequent elements
        res = []

        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                res.append(num)

                if len(res) == k:
                    return res
#final 