class Solution(object):
    def characterReplacement(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        counts = defaultdict(int)
        res = 0

        l = 0 # right pointer is the for loop
        maxCount = 0

        for r in range(len(s)):
            counts[s[r]] += 1
            maxCount = max(maxCount, counts[s[r]]) # It's either the current char or another one we already checked is bigger.  We don't care identity.

            while (r - l + 1) - maxCount > k: #As long as our window is INVALID, which we define as window length less max char is greater than k
                counts[s[l]] -= 1 # Remove left char from dict
                l += 1 #Drag left forward

            # WE DON'T HAVE TO UDPATE MAXCOUNT.  It was true at one point.  That answer was valid.  It will evalue to false basically from now on and won't change until we find a char that's bigger.  The last correct thing we got from it is the biggest valid string we've seen so far.

            res = max(res, r - l + 1) # Either current num or current window size

        return res