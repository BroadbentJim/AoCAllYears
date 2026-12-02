from math import prod
from collections import defaultdict

D = open("input.txt").readlines()

counts = defaultdict(int)
for row in D:
    num = int(row.strip())
    counts[num] += 1
    
sorted_keys = sorted(counts, key = lambda count: counts[count])
nums = sorted_keys[-3:]
print(sorted_keys, nums)
ans = prod(nums)
print(ans)

nums2 = sorted_keys[:3]
ans = prod(nums2)
print(ans)
