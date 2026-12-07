from lib.utils import loadInput
from collections import deque

possibleNumbers = set()
buttons = []

def main():
    inputData = loadInput("5").split(' ')
    for raw in inputData:
        butt = raw[1:-1]
        if (butt == "oct"):
            buttons.append(toOct)
        if (butt == "bksp"):
            buttons.append(bksp)
        if (butt[0] == "*"):
            amt = butt[1:]
            amt = int(amt)
            buttons.append(lambda n, amt=amt : mult(n, amt))
        if (butt[0] == "/"):
            amt = butt[1:]
            amt = int(amt)
            buttons.append(lambda n, amt=amt : div(n, amt))
        if ("->" in butt):
            nums = butt.split("->")
            a = int(nums[0])
            b = int(nums[1])
            buttons.append(lambda n, a=a, b=b : replace(n, a, b))
            continue
        if (butt[0].isnumeric()):
            amt = int(butt)
            buttons.append(lambda n, amt=amt : append(n, amt))
    for i in buttons:
        temp = i(0)
        possibleNumbers.add(temp)
        for j in buttons:
            temp = j(0)
            temp = i(temp)
            possibleNumbers.add(temp)
            for k in buttons:
                temp = k(0)
                temp = j(temp)
                temp = i(temp)
                possibleNumbers.add(temp)
    print(sum(possibleNumbers))

    possibleNumbers.clear()
    possibleNumbers.add(0)
    numsToCheck = deque([0])
    while numsToCheck:
        cur = numsToCheck.popleft()
        for butt in buttons:
            temp = butt(cur)
            if (temp <= 9999 and temp not in possibleNumbers):
                possibleNumbers.add(temp)
                numsToCheck.append(temp)
    print(sum(possibleNumbers))
    

def toOct(num: int) -> int:
    temp = str(oct(num))
    return int(temp[2:])

def bksp(num: int) -> int:
    if (num < 10):
        return 0
    temp = str(num)[:-1]
    return int(temp)

def append(num: int, val: int) -> int:
    if (num == 0):
        return val
    return int(str(num) + str(val))

def mult(num: int, val: int) -> int:
    return num * val

def div(num: int, val: int) -> int:
    return num // val

def replace(num: int, a: int, b: int) -> int:
    temp = str(num).replace(str(a), str(b))
    return int(temp)

if __name__ == "__main__":
    main()
