a = list(map(int, input().split()))
sorted_list = []
result = []

for num in reversed(a):
    left, right = 0, len(sorted_list)
    while left < right:
        mid = (left + right) // 2
        if sorted_list[mid] < num:
            left = mid + 1
        else:
            right = mid
    result.append(left)
    sorted_list.insert(left, num)
print(result[::-1])