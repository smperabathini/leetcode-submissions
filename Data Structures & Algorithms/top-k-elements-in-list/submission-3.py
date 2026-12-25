class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hm = defaultdict(int)
        for num in nums:
            hm[num] += 1
        heap = []
        heapq.heapify(heap)
        for key, value in hm.items():
            heapq.heappush(heap,(-value,key))
        res = []
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res
