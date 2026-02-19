def unique_elements(list1, list2):
    first = set(list1)
    second = set(list2)
    
    return list(first & second)



list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]

print(unique_elements(list1, list2))


