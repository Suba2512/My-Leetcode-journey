class Solution(object):
    def partitionLabels(self, s):
        """
        :type s: str
        :rtype: List[int]
        """
        lastindex={}
        for i in range(len(s)):
            lastindex[s[i]]=i
        res=[]
        start=end=0
        for i in range(len(s)):
            end=max(end,lastindex[s[i]])
            if i==end:
                res.append(end-start+1)
                start=i+1
        return res

        