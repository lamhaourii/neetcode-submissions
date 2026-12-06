class Solution:
    def numDecodings(self, s: str, i=None,  memo=None) -> int:
        
        if int(s[0])==0:
            return 0
        if memo is None:
            memo={}
            i=0
        
        if (len(s)-i)==1:
            return int(int(s[i])>0 and int(s[i])<10)
        if (len(s)-i)==2:
            return (int(int(s[i])>0)* int(int(s[i+1])>0 )) +(int(int(s[i:])>9 and int(s[i:])<27))
        if i in memo.keys():
            return memo[i]
        res= ((int(int(s[i])>0))* self.numDecodings(s, i+1, memo))+((int(int(s[i:i+2])>9 and int(s[i:i+2])<27))* self.numDecodings(s, i+2, memo))
        memo[i]=res
        return res

        