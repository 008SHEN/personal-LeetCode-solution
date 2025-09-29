# from collections import defaultdict 
# from collections import Counter
# df= defaultdict(int )
# df[2]
# print(df)
# str1="bsf1232312333b"
# count1=Counter(str1)
# print(count1)














# hash("a")
# print(hash("apple"))
# #print output : -6922777264840951482
# #A hash is just a number (often a large one) that is generated from data (like a string or number) using a hash function.


# #A hash table is a data structure that stores key-value pairs
# #It uses a hash function to quickly find the index where the value is stored.

# # Python uses hash tables behind the scenes for dictionaries and sets.
# index=hash("apple")%8
# print(index)
# s=set()
# print(s)
# s.add(1)
# s.add(2)
# s.add(3)
# print(s)
# #look
# if 1 in s:
#     print(True)
# s.remove(2)
# d={'bufan':23,'ester':21,'luck':12}
# d['shit']=9 # this way to add to dict 
# # print(d)
# # for key,vaule in d.items():
# #     print(f'{key}/{vaule}')

# for i in d:
#     print(i,d[i])
# for i in d:
#     print(i)
# for i in d:
#     print(d[i])

#  # we have keys() pre build method 


pattern = "abba", s = "dog cat cat dog"
dict={}
j=0
for i in pattern:
    if i not in dict:
        dict[i]=s[j]
        j+=1
print (dict.values())