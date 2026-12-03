class Solution:
    def backtrack(self,index,total,subset,result,target,candidates):
        if total == target:
            result.append(subset.copy())
            return
        elif total>target:
            return
        if index>=len(candidates):
            return
        subset.append(candidates[index])
        summ = total+candidates[index]
        self.backtrack(index,summ,subset,result,target,candidates)
        subset.pop()
        summ = total
        self.backtrack(index+1,summ,subset,result,target,candidates)
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        index=0
        total=0
        subset=[]
        result = []
        self.backtrack(index,total,subset,result,target,candidates)
        return result
