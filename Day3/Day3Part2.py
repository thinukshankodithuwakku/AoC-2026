count = 0

class coord:
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        
    def report(self):
        return f'({self.x}, {self.y})'
    
class squares:
    
    def __init__(self):
        self.record = []
        
    def add(self, coord):
        
        if not self.check(coord):
            self.record.append(coord)
            
        pass
        
    def check(self, coord):
        
        for square in self.record:
            
            points = 0
            for each in coord:
                for corners in square:
                    if each.x == corners.x and each.y == corners.y:
                        
                        points += 1
 
            if points == 4:
                return True
                
        return False
                    

def ch(g, y, x):
    if 0 <= y and y < len(g) and 0 <= x and x < len(g[0]):
        if g[y][x] == '#':
            return True
        else:
            return False
    else:
        return False

with open("Day3/input.txt", 'r') as f:

    grid = [line.rstrip() for line in f]
    
    
    square_tracker = squares()
    
    trees = []
    
    for y in range(0, len(grid)):
        for x in range(0, len(grid[y])):
            if(grid[y][x] == '#'):
                trees.append(coord(x, y))
                
                
    for y in range(0, len(grid)):
        for x in range(0, len(grid[y]) - 1):
            if(grid[y][x] == '#'):
                for each in trees:
                    
                    if not (each.x == x and each.y == y):
                    
                        x_dif = each.x - x
                        y_dif = each.y - y
                        
                        points = 0
                        

                        
                        if ch(grid, y + x_dif,x - y_dif):
                            points += 1
                            
                        if ch(grid, y + x_dif + y_dif, x - y_dif + x_dif):
                            points += 1 
                            
                        if points == 2:

                            corners = [coord(x, y), each, coord(x - y_dif, y + x_dif), coord(x - y_dif + x_dif, y + x_dif + y_dif)]
                            
                            if not square_tracker.check(corners):
                                square_tracker.add(corners)
                                count += 1
                            
    print(count)
