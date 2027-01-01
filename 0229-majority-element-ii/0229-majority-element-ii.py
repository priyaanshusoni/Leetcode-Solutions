class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:

        _map = {}

        ans = []

        n = len(nums)

        for i in range(n):
            curr_cnt = _map.get(nums[i], 0)
            _map[nums[i]] = curr_cnt + 1
        
     
        for num,value in _map.items():
            if value > n // 3:
                ans.append(num)

        
        return ans
