class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        countP = Counter(p)
        count = defaultdict(int)
        n = len(p)
        m = len(s)
        res = []
        if m<n:
            return []

        for i in range(n):
            count[s[i]] += 1
        
        if count == countP:
            res.append(0)
        l=0
        
        for i in range(n, len(s)):
            count[s[i]] += 1
            count[s[l]] -= 1
            if count[s[l]] == 0:
                del count[s[l]]
            l+=1

            if count == countP:
                res.append(i-n+1)

        return res



