with open("Day7/input.txt", 'r') as f:
    lines = [line.rstrip() for line in f]
    
    locs = {}


    def resolve(loc):
        if loc in locs:
            return locs[loc]

        l = ''

        for line in lines:
            first = line.split('is')[0].strip()
            if first == loc:
                l = line
                break

        if l == '':
            return [5,0]

        if 'at' in l:
            c = l.split('at')[1].strip().split(',')

            locs[loc] = [int(c[0]), int(c[1])]



        elif 'from' in l:
            e = l.split('is')[1].strip()
            c = e.split('from')[0].strip().split(',')
            anc = e.split('from')[1].strip()

            locs[loc] = [resolve(anc)[0] + int(c[0]), resolve(anc)[1] + int(c[1])]


        elif 'between' in l:
            e = l.split('between')[1].strip().split('and')

            a = resolve(e[0].strip())
            b = resolve(e[1].strip())

            locs[loc] = [int((a[0] + b[0])/2), int((a[1] + b[1])/2)]

        return locs[loc]

    for line in lines:
        resolve(line.split('is')[0].strip())

    print(locs['SHOVEL'])
  
        
