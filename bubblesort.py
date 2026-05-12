list1 = [33,41,78,92,36,1,0,45,21,17,106,98,118,33,4]
print(*list1)
swaps = True
while swaps:
	swaps = False
	for i in range(0, len(list1)-1):
		if list1[i] > list1[i+1]:
			list1[i], list1[i+1] = list1[i+1], list1[i]
			swaps = True
		print(*list1)
