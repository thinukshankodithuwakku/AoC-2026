def num(c):
    if c == 'o':
        return 1
    elif c == 'y':
        return 2
    elif c == 'g':
        return 3
    elif c == 'b':
        return 4
    elif c == 'v':
        return 5
    elif c == 'r':
        return 6
        
def rearrange(program):
    
    out = []
    
    while len(program) > 0 :
        scores = list(map(num, program))
        out.append(program[scores.index(max(scores))])
        del program[scores.index(max(scores))]
    
    return out

def traverse(inp, program):
    dist = 0
    
    for point in rearrange(program):
        
        if inp[dist] == point:
            dist += 1
        
        while inp[dist] != point:
            dist += 1

    return dist
    
    
print(traverse('roygbv' * 6000, list('googgrgorgvogbbgvgrgbogrvrbgogrgbvgovorbggogrvgvorogroogrorggovvbrggobogogoorovorgoovoooorvgvgbbovggbgrrggorgvorrbrvogrbgbrrobvvggbogoggrbgooggbvrborgvogbbobboogooororrggoobbrooogovggbgovgooobooggobrvobgoovvgbogboovvggogoggboobggobrobgrroobovrbvborbogovvroogbggvbbbggovobgbbrrvrbvvoovbgbgbggobvbbgggbrgogoroooooovrrgbrobggvroggbggorogbrgrogooroggbvorgggbvvorggoboooboogrvggggbovogvvbggrgovgggggvrrgoovgrrrbvvrggovgggoggbobborgvvgogrgoogogroovgggrgggoorgvogrgovgoggrggrgvooggoovobbgbbvvovgvbgbrovorogvobbborgogggrborbbvgbbvvgoovggvgbrgobbrbogbobbrvgrgvrovvvbbvvgvgboooggvrrvggogbogbgrooogoobvrbovgggbgvbvvgoovrggorgggvooggoovbgoobrbovrgobgbbrvgovrgbogobgobrrvvgvrvrboroobbrvvgrovobbgoogbrrggbggbgrbrbobggvovbgggovvgvoooggvobvgbvgrgbgbgboogobogggrobgovgovgvorogggrrbroggogrgrobrggovoggorrrbrgrgggbovvgvbroggrvgogoboogoogbvbobobbgborgggvbgoogbvgbgobvroovogobovgbvrbbbbrbgogggbbvvrgbrooovbvbbrggrobvgorogvgrgobogbrvggrrbrvbggbvoggvgrrrobb')))

