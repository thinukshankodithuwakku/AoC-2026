count = 0

with open("Day3/input.txt", 'r') as f:

    grid = [line.rstrip() for line in f]
    
    for y in range(0,len(grid)):
        for x in range(0, len(grid[y]) - 1):
            next_trees = []
            
            if grid[y][x] == '#':
            
                for i in range(x + 1,  len(grid[y])):
                    if grid[y][i] == '#':
                        next_trees.append(i)
                        
                for each in next_trees:
                    points = 0
                    
                    
                    if y + each - x < len(grid):
                    
                        if grid[y + each - x][x] == '#':
                            points += 1
                        
                        if grid[y + each - x][each] == '#':
                            points += 1
                            
                        if points == 2:
                            
                            count += 1
                        
    print(count)
