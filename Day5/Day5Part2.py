import sys
sys.setrecursionlimit(10000)



def evaluate(ins, disp):

    acc = ''

    for char in ins:
        if char != '[' and char != ']':
            acc += char 

    ins = acc

    if ins[0].isnumeric():
        if '->' in ins:
            lhs = ins[0]
            rhs = ins[len(ins) - 1]
            return int(str(disp).replace(lhs, rhs))


        elif ins.isnumeric():
            if disp == 0:
                return int(ins)
            else:
                return int(str(disp) + ins)

    elif ins == 'oct':
        return int(oct(disp)[2:len(oct(disp))])

    elif ins == 'bksp':
        if len(str(disp)) == 1:
            return 0
        else:
            return int(str(disp)[0:len(str((disp))) - 1])
            
    else:

        value = int(ins[1 : len(ins)])

        match ins[0]:
            case '*':
                return disp * value

            case '/':
                return disp // value

nums = set()


def press(disp, btns):

    for each in btns:
        raw = evaluate(each, disp)
        if len(str(raw)) <= 4 and not raw in nums:
            nums.add(raw)
            press(raw, btns)

    return 0




btns = '[*9] [oct] [1->9] [bksp] [/2] [9] [0->6] [4] [*5]'.split(' ')

press(0, btns)
print(sum(list(nums)))


