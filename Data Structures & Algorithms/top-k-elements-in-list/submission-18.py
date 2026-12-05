class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

# #method 1 : brute force (O(n^2))

#         klist=[]

#         res={}

#         for number in nums:

#             if number in res:

#                 res[number]+=1  #mistake: res[number]=count+1 (made no sense)
            
#             else:
#                 res[number]=1  #mistake:res[number]=1 was outside else block
        
#         new=list(sorted(res.values()))  #mistake: List,sort((res.values()))

#         n=len(new)

#         for i in range(n-1,n-1-k,-1): #mistake: (n-1,k)

#             target_value=new[i]

#             for key,val in res.items():
#                 if val==target_value:
#                     klist.append((key)) # mistake :- {key}
#                     del res[key]  # Prevents re-matching this key on duplicate values
#                     break         # Breaks inner loop after picking ONE matching key for target_value

#         return klist



# # Argument	Value in Code	What It Represents
# # 1. Start	n - 1	The last index of the list. Since Python lists are 0-indexed, a list of length n has its final (largest) item at n - 1.
# # 2. Stop	n - 1 - k	Where to stop (exclusive). Python stops right before reaching this number, ensuring the loop runs exactly k times.
# # 3. Step	-1	Move backward by 1. Without -1, Python defaults to +1 (moving forward) and wouldn't run at all.


# # METHOD - 2, OPTIMIZED (O(nlogn))

#         klist=[]

#         res={}

#         for number in nums:

#             if number in res:

#                 res[number]+=1  #mistake: res[number]=count+1 (made no sense)
            
#             else:
#                 res[number]=1  #mistake:res[number]=1 was outside else block
        
#         new=list(sorted(res.values()))  #mistake: List,sort((res.values()))

#         n=len(new)

#         # Get the threshold frequency of the kth most frequent element
#         threshold = new[n-k]

#         for key, val in res.items():
#             if val >= threshold:
#                 klist.append(key)

#         return klist[:k]

#         #USE OF [:k]

#         # for example take the list nums = [1, 1, 2, 3, 4] and k = 2.
# #         The loop scans {1: 2, 2: 1, 3: 1, 4: 1} one tuple at a time:
#             # 1. (1, 2): Is 2 >= 1? Yes → klist becomes [1]
#             # 2. (2, 1): Is 1 >= 1? Yes → klist becomes [1, 2]
#             # 3. (3, 1): Is 1 >= 1? Yes → klist becomes [1, 2, 3]
#             # 4. (4, 1): Is 1 >= 1? Yes → klist becomes [1, 2, 3, 4]
#             # Because 2, 3, and 4 all tied at the threshold frequency      of 1, klist temporarily ends up with 4 items instead of 2.

# # Phase 4: Slicing to k & Returning


# # return klist[:k]

# # • With k = 2, klist[:2] slices from index 0 up to index 2 (exclusive), keeping only indices 0 and 1.
# # • [1, 2, 3, 4][:2] evaluates to [1, 2].
# # • The function returns [1, 2].

# #HOW pop WORKS IN PYTHON :

# #  by default, .pop() removes and returns the very last element of a Python list.

# # How .pop() Works

# # • list.pop() (no arguments): Removes and returns the last item (index -1). This is super fast—O(1) time—because Python doesn't have to shift any other elements in memory.
# # • list.pop(i) (with an index): Removes and returns the item at index i (e.g., arr.pop(0) removes the first item). This is slower—O(n) time—because every element after index i has to shift left to fill the gap.


# #mehod 2 using defaultdict(int)

#         klist=[]

#         res=defaultdict(int)

#         for number in nums:

#               res[number]+=1  #mistake: res[number]=count+1 (made no sense)
        
#         new=list(sorted(res.values()))  #mistake: List,sort((res.values()))

#         n=len(new)

#         # Get the threshold frequency of the kth most frequent element
#         threshold = new[n-k]

#         for key, val in res.items():
#             if val >= threshold:
#                 klist.append(key)

#         return klist[:k]



# #METHODE -3 (BUCKET SORT - OPTIMAL APPROACH)
#         count ={}
#         freq = [[] for i in range(len(nums)+1)]

#         for num in nums:

#             count[num] = 1+count.get(num,0)

#         for num, cnt in count.items():
#             freq[cnt].append(num)

#         res = []

#         for i in range(len(freq)-1,0,-1):

#             for num in freq[i]:
#                 res.append(num)
#                 if len(res)==k:
#                     return res 


        result =[]
        count = defaultdict(int)
        freq = [[] for i in range(len(nums)+1)]

        for num in nums:
            count[num]+=1

        for num,cnt in count.items():
            freq[cnt].append(num)

        for i in range(len(freq)-1,0,-1):

            for num in freq[i]:
                result.append(num)
                if len(result)==k:
                    return result 

