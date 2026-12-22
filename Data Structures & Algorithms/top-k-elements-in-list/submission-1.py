class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = [[] for _ in range (len(nums) + 1)]
        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) + 1

        for num, count in counts.items():
            frequency[count].append(num)

        answer = []
        cur_idx = -1
        while len(answer) < k:
            if element := frequency[cur_idx]:
                answer.extend(element)
            cur_idx -= 1

        return answer