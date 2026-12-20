def isn(grid, x, y,):
    if x < 0 or y < 0 or y >= len(grid) or x >= len(grid[0]):
        return True
    else:
        return grid[y][x] == '#'

    
def isc(grid, x, y):
    if x < 0 or y < 0 or y >= len(grid) or x >= len(grid[0]):
        return False
    else:
        return grid[y][x] != '#' and grid[y][x] != '.'


def fill(grid):

    

    while True:
        changed = False



        for y in range(0, len(grid)):
            for x in range(0, len(grid[0])):

                if grid[y][x] == '.':


                    l = ['L', '-', 'F', '.']
                    r = ['J', '7', '-', '.']
                    u = ['F', '7', '|', '.']
                    d = ['J', 'L', '|', '.']

                    l_2 = l.copy()
                    l_2.pop()

                    r_2 = r.copy()
                    r_2.pop()

                    u_2 = u.copy()
                    u_2.pop()

                    d_2 = d.copy()
                    d_2.pop()

                    up_blocked = y <= 0 or not grid[y - 1][x] in u
                    down_blocked = y >= len(grid) - 1 or not grid[y + 1][x] in d
                    left_blocked = x <= 0 or not grid[y][x - 1] in l
                    right_blocked = x >= len(grid[0]) - 1 or not grid[y][x + 1] in r

                    u_2_blocked = y <= 0 or not grid[y - 1][x] in u_2
                    d_2_blocked = y >= len(grid) - 1 or not grid[y + 1][x] in d_2
                    l_2_blocked = x <= 0 or not grid[y][x - 1] in l_2
                    r_2_blocked = x >= len(grid[0]) - 1 or not grid[y][x + 1] in r_2
                    

                    if up_blocked and left_blocked and not down_blocked and not right_blocked:
                        changed = True
                        grid[y][x] = 'F'
                    elif up_blocked and right_blocked and not down_blocked and not left_blocked:
                        changed = True
                        grid[y][x] = '7'
                    elif not right_blocked and not up_blocked and down_blocked and left_blocked:
                        changed = True
                        grid[y][x] = 'L'
                    elif down_blocked and right_blocked and not up_blocked and not left_blocked:
                        changed = True
                        grid[y][x] = 'J'


                    elif left_blocked and right_blocked and not up_blocked and not down_blocked:
                        changed = True
                        grid[y][x] = '|'


                    elif up_blocked and down_blocked and not left_blocked and not right_blocked:
                        changed = True
                        grid[y][x] = '-'

                    elif l_2_blocked and u_2_blocked and not r_2_blocked and not d_2_blocked:
                        changed = True
                        grid[y][x] = 'F'

                    elif r_2_blocked and u_2_blocked and not l_2_blocked and not d_2_blocked:
                        changed = True
                        grid[y][x] = '7'

                    elif l_2_blocked and d_2_blocked and not r_2_blocked and not u_2_blocked:
                        changed = True
                        grid[y][x] = 'L'

                    elif d_2_blocked and r_2_blocked and not l_2_blocked and not u_2_blocked:
                        changed = True
                        grid[y][x] = 'J'

                    elif u_2_blocked and d_2_blocked and not l_2_blocked and not r_2_blocked:
                        changed = True
                        grid[y][x] = '-'

                    elif l_2_blocked and r_2_blocked and not u_2_blocked and not d_2_blocked:
                        changed = True
                        grid[y][x] = '|'

       




        if not changed:
            break


                
def calc(grid):

    total = 0

    time = {
            '|' : 2,
            '-' : 3,
            'F' : 5, 
            '7' : 7,
            'L' : 11,
            'J' : 13
        }
    
    for y in range(0, len(grid)):
        for x in range(0, len(grid[0])):
            #print(x,y)
            if grid[y][x] != '#' and grid[y][x] != '.':
                total += time[grid[y][x]] * (1 + y + x * 1000)

    return total
    
if __name__ == '__main__':
    with open("Day9/input.txt", 'r') as f:
        grid = [list(line.rstrip()) for line in f]

        fill(grid)

        
        print("Part1", calc(grid))