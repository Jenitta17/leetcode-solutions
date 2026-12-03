class Solution(object):
    def minimumTotal(self, triangle):
        n = len(triangle)
        for i in range(n - 2, -1, -1):
            for j in range(len(triangle[i])):
                below_left = triangle[i+1][j]
                below_right = triangle[i+1][j +1]
                if below_left < below_right:
                    triangle[i][j] = triangle[i][j] + below_left
                else:
                    triangle[i][j] = triangle[i][j] + below_right
        return triangle[0][0]
