import random
list3 = [4,5,7,2,1,3,8,6,0,9]
print(*list3)
def issorted(list):
	sorted = True
	for i in range(0, len(list)-1):
		if list[i] > list[i+1]:
			sorted = False
	return sorted
while not issorted(list3):
	for i in range(len(list3)):
		item = list3.pop(random.randint(0, len(list3)-1))
		list3.insert(random.randint(0, len(list3)-1), item)
	print(*list3)
