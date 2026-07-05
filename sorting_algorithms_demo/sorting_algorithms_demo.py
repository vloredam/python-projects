import random
import time

def generate_random_list(n):
    values = []
    
    for i in range(n):
        values.append(random.randint(0, 999))
    return compare(values)

def direct_selection(values):
    n = len(values)

    for i in range(n-1):
        min_index = i
        
        for j in range(i+1, n):
            if values[j] < values[min_index]:
                min_index = j
        values[i], values[min_index] = values[min_index], values[i]
        
    return values

def bubble(values):
    n = len(values)

    for i in range(n-1, 0, -1):
        for j in range(i):
            if values[j] > values[j+1]:
                values[j], values[j+1] = values[j+1], values[j]
    
    return values
    
def short_bubble(values):
    n = len(values)

    for i in range(n-1, 0, -1):
        changed = False
        for j in range(i):
            if values[j] > values[j+1]:
                values[j], values[j+1] = values[j+1], values[j]
                changed = True
        if not changed:
            return values
    
    return values
    
def compare(values):
    l1 = values[:]
    l2 = values[:]
    l3 = values[:]
    
    start_time = time.perf_counter()
    bubble(l1)
    end_time = time.perf_counter()
    delta1 = end_time - start_time
    print(f"Bubble completed in {delta1:.6f} seconds")
       
    start_time = time.perf_counter()
    short_bubble(l2)
    end_time = time.perf_counter()
    delta2 = end_time - start_time
    print(f"Short bubble completed in {delta2:.6f} seconds")
       
    start_time = time.perf_counter()
    direct_selection(l3)
    end_time = time.perf_counter()
    delta3 = end_time - start_time
    print(f"Direct selection completed in {delta3:.6f} seconds")
        
    if delta1 <= delta2 and delta1 <= delta3:
        return "Bubble"

    elif delta2 <= delta1 and delta2 <= delta3:
        return "Short bubble"

    else:
        return "Direct selection"        
        
def main():
    n = int(input("Choose the List size (1-999): "))
    print(f"\nThe fastest algorithm was: {generate_random_list(n)}")
    
main()