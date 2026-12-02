class Solution:
    def solve(self,index,total,bracket,result):
        if index>=len(bracket):
            if total==0:
                result.append("".join(bracket))
            return
        if total>len(bracket)//2:
            return
        elif total<0:
            return
        bracket[index] = "("
        summ= total +1
        self.solve(index+1,summ,bracket,result)
        bracket[index] = ")"
        summ=total -1
        self.solve(index+1,summ,bracket,result)

    def generateParenthesis(self, n: int) -> list[str]:
        index = 0
        total=0
        bracket= [""] * (2*n)
        result = []
        self.solve(index,total,bracket,result)
        return result
