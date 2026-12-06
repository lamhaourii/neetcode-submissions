class Solution:
    def numDecodings(self, s: str, memo=None) -> int:
        
        if int(s[0])==0:
            return 0
        if memo is None:
            memo={}
        
        if len(s)==1:
            return int(int(s)>0 and int(s)<10)
        if len(s)==2:
            return (int(int(s[0])>0)* int(int(s[1])>0 )) +(int(int(s)>9 and int(s)<27)) 
        if len(s) in memo.keys():
            return memo[len(s)]
        res= ((int(int(s[0])>0))* self.numDecodings(s[1:], memo))+((int(int(s[:2])>9 and int(s[:2])<27))* self.numDecodings(s[2:], memo))
        memo[len(s)]=res
        return res

        