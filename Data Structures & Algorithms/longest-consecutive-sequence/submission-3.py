class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:


        numset=set(nums)

        largest=1

        if not nums:
            return 0

        for num in numset:


            if num-1 not in numset:

                current_seq=1

                while num+1 in numset:

                    current_seq+=1

                    num+=1
                
            

                largest=max(largest,current_seq)
        
        return largest
        