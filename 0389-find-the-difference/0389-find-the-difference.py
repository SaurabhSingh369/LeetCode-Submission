class Solution(object):
    def findTheDifference(self, s, t):
        for ch in set(t):
            if t.count(ch) > s.count(ch):
                return ch
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        