class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:


        i=0
        n= len(numbers)
        j=n-1

        if not numbers:

            return []
            
        while i < j:

            total = numbers[i] + numbers[j]

            if total == target:

                return [i+1,j+1]

            elif total > target:

                j-=1
            else: 

                i+=1


        