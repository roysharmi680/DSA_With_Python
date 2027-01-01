
class Solution:
    def distinctNumbers(self, nums, k):
        freq = {}
        ans = []

        # Step 1: Create the first window
        for i in range(k):
            freq[nums[i]] = freq.get(nums[i], 0) + 1

        ans.append(len(freq))

        # Step 2: Slide the window
        for i in range(k, len(nums)):

            # Remove the outgoing element
            old = nums[i - k]
            freq[old] -= 1

            if freq[old] == 0:
                del freq[old]

            # Add the incoming element
            freq[nums[i]] = freq.get(nums[i], 0) + 1

            # Count distinct elements
            ans.append(len(freq))

        return ans
