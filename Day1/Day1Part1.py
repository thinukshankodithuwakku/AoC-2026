with open("Day1/input.txt", 'r') as f:

    lines = [line.rstrip() for line in f]
    
    ids = []
    
    
    for line in lines:
        if not line in ids:
            ids.append(line)
        
    frequency = [0 for i in range(len(ids))]    
        
    for line in lines:
        frequency[ids.index(line)] += 1
        
    
    a = int(ids[frequency.index(max(frequency))])
    

    
    del ids[frequency.index(max(frequency))]
    frequency.remove(max(frequency))
    
    b = int(ids[frequency.index(max(frequency))])
    
    del ids[frequency.index(max(frequency))]
    frequency.remove(max(frequency))
    
    c = int(ids[frequency.index(max(frequency))])
    
    print(a * b * c)
