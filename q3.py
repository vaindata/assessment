nums = list(map(int, input().split()))
k = int(input())

prefix_sum = [0]*len(nums)
for i in range(len(nums)):
    if i == 0:
        prefix_sum[i] = nums[i]
    else:
        prefix_sum[i] = prefix_sum[i-1] + nums[i]
prefix_sum_dict = dict()

## Since input can be negative, storing the count of prefix sum in dict
for i in range(len(prefix_sum)):
    prefix_sum_dict[prefix_sum[i]] = prefix_sum_dict.get(prefix_sum[i], 0) + 1
count = 0 

for i in range(len(nums)):
    if prefix_sum[i] == k:
        count += 1
    elif prefix_sum[i] - k in prefix_sum_dict:
        count += prefix_sum_dict[prefix_sum[i] - k] 
print(count)