list = ['Mango', 'Apple', 'Orange', 'Cantoloupe', 'Guava', 'Wantermelon']
print(f"Length of the list: {len(list)}")
print(f"The first item is: {list[0]}")
print(f"The last item is: {list[5]}")
list.append('Papaya')
print(f"Updated list: {list}")
list.remove('Apple')
print(f"The final list: {list}")
list.sort()
print(f"The sorted list: {list}")
list.pop(3)
print(f"The popped item in the list: {list}")
sliced = list[:2+1]
print(f"The sliced list is: {sliced}")