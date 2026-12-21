class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #Creo struttura
        count = {}
        freq = [[] for i in range(len(nums)+1)]

        #Conto frequenze
        for num in nums:
            count[num] = 1 + count.get(num, 0)
        
        #Inverto key-value
        for num, cnt in count.items():
            freq[cnt].append(num)
        
        #Leggo all'indietro
        res = []
        for i in range (len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res