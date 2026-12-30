class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        if k == 0:
            return False
        unique_sorted = sorted(set(nums))
        rank_map = {val: idx for idx, val in enumerate(unique_sorted)}
        
        seen_mask = 0
        
        for i, num in enumerate(nums):
            idx = rank_map[num]
            
            if seen_mask & (1 << idx):
                return True
            
            seen_mask |= (1 << idx)
            
            if i >= k:
                old_idx = rank_map[nums[i - k]]
                seen_mask ^= (1 << old_idx)
            
        return False