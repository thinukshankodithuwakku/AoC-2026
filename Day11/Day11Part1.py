def evaluate(acc, line):
    expr = line.split('=')[1].strip()

    if 'if' in expr:

        asgn = expr.split('if')[0].strip()
        cond = expr.split('if')[1].strip()

        lhs = cond.split(' ')[0]
        op = cond.split(' ')[1]
        rhs = cond.split(' ')[2]

        l = 0
        r = 0
        if lhs == 'acc':
            l = acc
        else:
            l = int(lhs)

        if rhs == 'acc':
            r = acc
        else:
            r = int(rhs)

        if op == '<' and l < r:
            return evaluate(acc, 'acc = ' + asgn)
        elif op == '>' and l > r:
            return evaluate(acc, 'acc = ' + asgn)


    else:
        lhs = expr.split(' ')[0]
        op = expr.split(' ')[1]
        rhs = expr.split(' ')[2]

        l = 0
        r = 0
        if lhs == 'acc':
            l = acc
        else:
            l = int(lhs)

        if rhs == 'acc':
            r = acc
        else:
            r = int(rhs)

        if op == '+':

            return l + r 

        elif op == '-':

            return l - r

    return acc

with open("Day11/input.txt", 'r') as f:
    lines = [line.rstrip() for line in f]

    acc = 412

    for line in lines:
        acc = evaluate(acc, line)



    print(acc)