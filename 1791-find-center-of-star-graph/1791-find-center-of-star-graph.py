class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        for i in range(len(edges)):
            for j in range(len(edges[i])):
                if edges[i][j] in edges[i+1]:
                    return edges[i][j]
        