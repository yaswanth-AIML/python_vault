class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        se=set()
        for i in bulbs:
            if i in se:
                se.remove(i)
            else:
                se.add(i)
        return sorted(se)
