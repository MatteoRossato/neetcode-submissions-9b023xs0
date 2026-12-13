class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        return len(set(nums)) < len(nums) 
        #Confrontiamo la lunghezza inziale con set, il set toglie duplicati