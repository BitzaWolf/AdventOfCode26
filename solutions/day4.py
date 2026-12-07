from lib.utils import loadInput

colors = "roygbiv"

def main(inputData: str):
    answer = 0
    for barcode in inputData.splitlines():
        length = 0

        # count unique colors in code. The smallest pattern needs 1 of each color
        for c in colors:
            if (barcode.__contains__(c)):
                length += 1

        # Are there only "?" or 1 unique color? The solution is always 1.
        if (length < 2):
            answer += 1
            continue

        while True:
            i = 0
            valid = True
            # Pluck apart the Barcode by stripping each i-th letter from the barcode.
            # In order for any pattern to work, each letter in that group has to be
            # the same or a be a wildcard "?"
            while (i < length):
                printed = set(barcode[i::length]) # Pluck apart the barcode and set aside only unique characters
                printed.discard("?")              # Remove the wildcard
                if (len(printed) >= 2):           # If we have 2 or more colors, then no pattern of this length will work.
                    valid = False
                    break
                i += 1
            if (valid):
                break
            length += 1
        answer += length
    print(answer)

        

if __name__ == "__main__":
    inputData = loadInput("4")
    main(inputData)
    inputData = "".join(inputData.split())
    main(inputData)
