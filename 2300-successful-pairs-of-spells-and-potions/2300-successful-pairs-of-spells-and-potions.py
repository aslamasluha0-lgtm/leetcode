class Solution(object):
    def successfulPairs(self, spells, potions, success):
        """
        :type spells: List[int]
        :type potions: List[int]
        :type success: int
        :rtype: List[int]
        """
        from bisect import bisect_left
        potions.sort()
        return [len(potions) - bisect_left(potions, (success + spell - 1) // spell) for spell in spells]