class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        middle_row = len(matrix) // 2
        start_row = 0
        end_row = len(matrix) - 1

        while start_row <= end_row:
            row = matrix[middle_row]
            middle_col = len(row) // 2
            start_col = 0
            end_col = len(row) - 1
            while start_col <= end_col:
                el = row[middle_col]
                if el == target:
                    return True

                elif el > target:
                    end_col = middle_col - 1

                else:
                    start_col = middle_col + 1

                middle_col = (start_col + end_col) // 2

            if el > target:
                end_row = middle_row - 1
            else:
                start_row = middle_row + 1

            middle_row = (start_row + end_row) // 2
        return False



print(Solution().searchMatrix(matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13))