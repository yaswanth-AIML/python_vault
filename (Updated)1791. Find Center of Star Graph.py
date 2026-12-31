class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        fi,se=edges[0]
        f,s=edges[1]
        if fi==f or fi==s:
            return fi
        else:
            return se
