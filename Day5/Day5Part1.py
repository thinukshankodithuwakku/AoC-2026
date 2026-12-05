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

            out = ''

            for digit in str(disp):
                if digit == lhs:
                    out += rhs
                else:
                    out += digit

            return int(out)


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


def iterate(inp):

    raw = inp.split(' ')

    buttons = []

    for each in raw:
        buttons.append(each)
        buttons.append(each)
        buttons.append(each)

    out = []



    for i in range(0, len(buttons)):
        A = buttons[i]

        n = evaluate(A,0)

        if not n in out:
            
            out.append(n)

        a = buttons.copy()
        del a[i]

        for j in range(0, len(a)):
            B = a[j]

            n = evaluate(A, 0)
            n = evaluate(B, n)

            

            if not n in out:
                out.append(n)
        
            
            b = a.copy()
            
            del b[j]


            for k in range(0, len(b)):
                C = b[k]


                n = evaluate(A, 0)
                n = evaluate(B, n)
                n = evaluate(C, n)

                if not n in out:
                    out.append(n)

    return sum(out)

print(iterate('[*9] [oct] [1->9] [bksp] [/2] [9] [0->6] [4] [*5]'))
