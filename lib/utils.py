import os

def loadInput(day: str) -> str:
    input_path = f"inputs/day{day}.txt"
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Can't find it mate. u_u (Input file for day {day} does not exist.)")
    
    with open(input_path, 'r') as file:
        return file.read()
