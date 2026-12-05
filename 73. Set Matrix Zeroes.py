class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        findrows =  set()
        findcloumns =  set()
        row = len(matrix)
        column =  len(matrix[0])

        # print(f"{row} x {column}")

        for i in range(row):
            for j in range(column):
                if matrix[i][j] == 0:
                    findrows.add(i)
                    findcloumns.add(j)

        # print(f"rows : {findrows}")
        # print(f"columns :{findcloumns}")

        for r in findrows:
            for c in range(column):
                matrix[r][c] = 0

        for c in findcloumns:
            for r in range(row):
                matrix[r][c] = 0

        return matrix


matrix = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
obj = Solution().setZeroes(matrix)
print(obj)