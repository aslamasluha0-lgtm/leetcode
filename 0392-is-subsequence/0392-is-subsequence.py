
class Solution(object):
    def isSubsequence(self, s, t):
     ps=0
     pt=0
     while ps<len(s) and pt<len(t):
        if s[ps]==t[pt]:
            ps=ps+1
        pt=pt+1
     return ps>=len(s)
        
        