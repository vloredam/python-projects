#Recursive Binary Search
def binary_search(list, element, min=0, max=None):
    if max == None:
        max = len(list)-1
        
    if max < min:
        return False
    else:
        centre = (max + min)//2
        
    if list[centre] > element:
        return binary_search(list, element, min, centre-1)
        
    elif list[centre] < element:
        return binary_search(list, element, centre + 1, max)
        
    else:
        return centre