from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_len = len(s)
        t_len = len(t)

        # initlaize dicts with value = 1 for each character
        s_dict = defaultdict(lambda: 1)
        t_dict = defaultdict(lambda: 1)

        if s_len == t_len:
            for i in range(s_len):
                if(s[i] in s_dict):
                    s_dict[s[i]] += 1
                else:
                    s_dict[s[i]] = 1
                if(t[i] in t_dict):
                    t_dict[t[i]] += 1
                else:
                    t_dict[t[i]] = 1
            # Compare both dicts
            print(s_dict)
            print(t_dict)
            return s_dict == t_dict

        # No need to parse string if string lengths dont match
        else:
            return False
        