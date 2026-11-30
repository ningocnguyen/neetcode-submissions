class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        if image[sr][sc] == color:
            return image

        rows, cols = len(image), len(image[0])
        color_o = image[sr][sc]
        
        def dfs(r,c):
            if r<0 or c<0 or c>=cols or r>=rows or image[r][c] != color_o:
                return
            image[r][c] = color
            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1)

        dfs(sr,sc)
        return image


        