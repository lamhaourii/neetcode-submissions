class Solution:
    def wordBreak(self, s: str, wordDict: List[str], memo=None) -> bool:
        if memo is None:
            memo={}
        if s in wordDict:
            return True
        if len(s) in memo.keys():
            return memo[len(s)]
        for i in range(len(s)-1, -1,-1):
            res=True
            if s[i:] in wordDict:
                _res= bool(res*self.wordBreak(s[:i], wordDict, memo))
                memo[len(s[:i])]= _res
                return _res
            if i ==0:
                if s not in wordDict:
                    return False
        return bool(res)
