from lib.utils import loadInput
from collections import Counter

def main():
    inputData = loadInput("1")
    count = Counter(inputData.splitlines())
    countByFreq = dict(sorted(count.items(), key=lambda pair: pair[1]))
    answer = 0
    for id in list(countByFreq)[-3:]:
        if (answer == 0):
            answer = int(id)
            continue
        answer *= int(id)
    print(answer)

    answer = 0
    for id in list(countByFreq)[:3]:
        if (answer == 0):
            answer = int(id)
            continue
        answer *= int(id)
    print(answer)
             
    
        
		
        
        
        

if __name__ == "__main__":
    main()
