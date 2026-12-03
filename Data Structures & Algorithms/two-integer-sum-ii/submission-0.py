class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        L, R = 0, len(numbers) -1 

        while L < R: 
            added = numbers[L] + numbers[R]
            if added == target: 
                return [L+1,R+1]
            elif added < target:
                L += 1 
            elif added > target:
                R-=1
            
            
                

