list2 = [44,78,90,21,33,45,67,9,100,23]
print(*list2)
sorted = []
while list2:
	sorted.append(list2.pop(0))
	if len(sorted) > 1:
		pos = len(sorted) - 1
		while sorted[pos] < sorted[pos-1]:
			sorted[pos], sorted[pos-1] = sorted[pos-1], sorted[pos]
			pos -= 1
			print(*sorted, end=" ")
			print(*list2)
			if pos == 0: break
print(*sorted)
