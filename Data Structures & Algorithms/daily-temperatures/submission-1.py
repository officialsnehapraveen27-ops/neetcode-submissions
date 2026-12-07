class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        n=len(temperatures)
        stack=[]
        result=[0]*n

        if not temperatures:

            return []

        for index,temp in enumerate(temperatures):

            while stack and temp > stack[-1][0]:

                stackTemp, stackIndex = stack.pop()

                result[stackIndex] = index - stackIndex #calculate after how many days the higher temp was 

            
            stack.append([temp,index])

        
        return result

        