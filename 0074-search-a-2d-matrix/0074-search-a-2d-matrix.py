class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        lo=0
        ho=len(matrix)-1
        while lo<=ho:
            mid=(lo+ho)//2
            m=matrix[mid]
            if m[-1]==target:
                return True
            elif m[-1]>target:
                ho=mid-1
            else:
                lo=mid+1
        row=lo
        low=0
        high=len(m)-1  
        if row>=len(matrix):
            return False
        m=matrix[row] 
        while low<=high:
            midy=(low+high)//2
            if m[midy]==target:
                return True
            elif m[midy]>target:
                high=midy-1
            else:
                low=midy+1
            
        return False
        