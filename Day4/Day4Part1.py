def splitintoblocks(string, n):
    
    while len(string) % n != 0:
        string += '?'
        
    
    s = list(string)
    out = []
    builder = ''
    while len(s) > 0:
        for i in range(n):
            if len(s) > 0:
                builder += s.pop(0)
            
        out.append(builder)
        builder = ''
        
    return out
        


def check(ins, s):
    blocks = splitintoblocks(ins,s)

    for i in range(0, len(blocks[0])):
        j = 0
        
        while j < len(blocks) and blocks[j][i] == '?':
            j += 1
            
        if j >= len(blocks):
            char = '?'
        else:
            char = blocks[j][i]
            
        
        for each in blocks:
            if each[i] != char and each[i] != '?':
                return False
                
        
    return True

def find(ins):
    s = 1
    
    while not check(ins, s):
        s += 1
        
    blocks = splitintoblocks(ins, s)
    
    record = ['?' for i in range(s)]
    
    for i in range(0, s):
        for each in blocks:
            if each[i] != '?':
                record[i] = each[i]
                
    return len(record)
    
with open("Day4/input.txt", 'r') as f:
    lines = [line.rstrip() for line in f]
    
    count = 0
    for line in lines:
        count += find(line)
        
    print(count)
