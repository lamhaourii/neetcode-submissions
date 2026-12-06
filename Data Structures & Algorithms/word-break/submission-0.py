class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        if s in wordDict:
            return True

        for i in range(len(s)-1, -1,-1):
            res=True
            if s[i:] in wordDict:
                return bool(res*self.wordBreak(s[:i], wordDict))
            if i ==0:
                if s not in wordDict:
                    return False
        return bool(res)
            

            
            
        