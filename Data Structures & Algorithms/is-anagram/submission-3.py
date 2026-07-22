class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_table = {}
        t_table = {}


        for elem in s:
            if elem in s_table.keys():
                s_table[elem] +=1 
            else:
                s_table[elem] = 1
        
        for t_elem in t:
            if t_elem in t_table.keys():
                t_table[t_elem] +=1 
            else:
                t_table[t_elem] = 1
    
        
        if len(s_table) != len(t_table):
            return False

        for value in s_table.keys():
            if value not in t_table.keys():
                return False 
            elif t_table[value] != s_table[value]:
                return False 
        print(s_table)
        print(t_table)
        return True    

        