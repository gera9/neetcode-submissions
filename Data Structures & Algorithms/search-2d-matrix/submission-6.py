class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def helper(matrix: List[List[int]], target: int, l: int, h: int) -> bool:
            if h <= l:
                return target in matrix[l]

            m = l+(h-l)//2
            
            if target in matrix[m]: 
                return True
    
            if target < matrix[m][0]:
                return helper(matrix, target, l, m)

            return helper(matrix, target, m+1, h)


        return helper(matrix, target, 0, len(matrix)-1)