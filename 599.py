class Solution:
    def findRestaurant(self, list1: List[str], list2: List[str]) -> List[str]:
        dict1 = {}
        dict2 = {}
        output = []
        m = max(len(list1), len(list2))
        big = m + m

        for i in range(len(list1)):
            if list1[i] not in dict1:
                dict1[list1[i]] = i
        
        for j in range(len(list2)):
            if list2[j] not in dict2:
                dict2[list2[j]] = j

        k1 = list(dict1.keys())
        k2 = list(dict2.keys())

        for k in range(len(k1)):
            for g in range(len(k2)):
                if k1[k] == k2[g]:
                    curr_sum = dict1[k1[k]] + dict2[k2[g]]  # curr
                    if curr_sum < big:
                        big = curr_sum #  c
                        output = [k1[k]]   # you can output=[k1[k]] to assign the currery smallest same elemnt , so every time there is new smallest same element will replace by it 
                    elif curr_sum == big: # if they are same vaule add then too 
                        output.append(k1[k])

        return output
