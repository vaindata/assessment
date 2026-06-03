
s = input()
k = int(input())

count = dict()
left, max_count = 0, 0

for right in range(len(s)):
    count[s[right]] = count.get(s[right], 0) + 1
    max_count = max(max_count, count[s[right]]) # Unique character occurance count between left and right
    if right - left + 1 > k + max_count: # If the current substring length is greater than k then left pointer will be moved to the right until the condition is satisfied
        count[s[left]] -= 1
        left += 1
print(len(s) - left)