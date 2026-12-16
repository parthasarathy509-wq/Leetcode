class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        low=0
        high=len(matrix)-1
        while low <=high:
            mid=(high+low)//2
            if matrix[mid][-1]==target:
                return True
            elif matrix[mid][-1]>target:
                high=mid-1
            else:
                low=mid+1
        row=low
        if row>len(matrix)-1:
            return False
        m=matrix[row]
        low,high=0,len(m)-1
        while low<=high:
            mid=(high+low)//2
            if m[mid]==target:
                return True
            elif m[mid]>target:
                high=mid-1
            else:
                low=mid+1
        return False
        