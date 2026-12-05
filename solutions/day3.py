from lib.utils import loadInput
from typing import NamedTuple

def main():
    inputData = loadInput("3")
    maps = inputData.split("WOLF")
    for map in maps:
        print(countSquares(map))
    for map in maps:
        print(partTwo(map))

def countSquares(map: str) -> int:
    forest = map.strip().splitlines()
    width = forest[0].__len__()
    height = forest.__len__()
    row = 0
    col = 0
    squares = 0
    while (row < height - 1):
        while (col < width - 1):
            if (forest[row][col] != "#"):
                col += 1
                continue
            # We found a tree in possibly a top-left corner
            i = 1
            while (col + i < width):
                if (forest[row][col + i] == "#"):
                    if (row + i < height and forest[row + i][col] == "#" and forest[row + i][col + i] == "#"):
                        squares += 1
                i += 1
            col += 1
        row += 1
        col = 0
            
    return squares

def partTwo(map: str) -> int:
    forest = map.strip().splitlines()
    width = forest[0].__len__()
    height = forest.__len__()
    row = 0
    col = 0
    squares = 0
    while (row < height - 1):
        while (col < width - 1):
            if (forest[row][col] != "#"):
                col += 1
                continue
            # We found a tree possibility in a top-left corner
            vector = 1 + 0j
            while (row + vector.imag < height):
                while (col + vector.real < width):
                    x = col + int(vector.real)
                    y = row + int(vector.imag)
                    if (forest[y][x] == "#"):
                        # Possibly a square, let's rotate the vector from this new position and see if we find trees
                        rot = vector * 1j
                        x += int(rot.real)
                        y += int(rot.imag)
                        if (0 <= x < width and 0 <= y < height and forest[y][x] == "#"):
                            # one more time
                            rot = rot * 1j
                            x += int(rot.real)
                            y += int(rot.imag)
                            if (0 <= x < width and 0 <= y < height and forest[y][x] == "#"):
                                squares += 1
                    vector += 1 + 0j
                vector = complex(1, vector.imag + 1)
            col += 1
        row += 1
        col = 0
    return squares

if __name__ == "__main__":
    main()
