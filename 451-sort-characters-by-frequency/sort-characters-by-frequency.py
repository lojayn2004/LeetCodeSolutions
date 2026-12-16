import heapq


class Solution:
    def frequencySort(self, s: str) -> str:
        mp = {}
        for x in s:
            if x not in mp:
                mp[x] = 1
            else:
                mp[x] += 1

        heap = [(-y, x) for x, y in mp.items()]
        heapq.heapify(heap)

        ans = ""
        while heap:
            neg_y, x = heapq.heappop(heap)
            for _ in range(-neg_y):
                ans += x
        return ans