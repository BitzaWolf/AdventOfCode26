from lib.utils import loadInput
from collections import Counter

waypoints = ['r','o','y','g','b','v']
slowpoints = ['r','v','b','g','y','o']

def main():
    inputData = loadInput("2")
    inputs = inputData.splitlines()
    for program in inputs:
        print(runProgram(program))
    # Part 2
    inputData = loadInput("2")
    inputs = inputData.splitlines()
    for program in inputs:
        count = Counter(program)
        arranged = ""
        for slow in slowpoints:
            arranged += count.get(slow, 0) * slow
        print(runProgram(arranged))

def runProgram(program: str) -> int:
    distance = 0
    i = 0
    curIndex = 0
    while i < program.__len__():
        nextIndex = waypoints.index(program[i])
        diff = nextIndex - curIndex
        if (diff <= 0):
            diff += waypoints.__len__()
        distance += diff
        curIndex = nextIndex
        i += 1
    return distance


if __name__ == "__main__":
    main()
