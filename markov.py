import os
import json
from pathlib import Path
from random import choice


INPUT_DATA = "input_data" # files in this directory are read for input data
DEGREE = 2
NAMES = 10 # how many names will be generated
MIN_LENGTH = 3 # minimum character count
MAX_LENGTH = 12 # maximum character count

def markov(infile, output):
    try:
        data = json.loads(
            infile.read_text()
        )

        n = 1

        while n <= NAMES:
            pointer = "_" * DEGREE
            chars = []
            next_char = choice(data[pointer])

            while True:
                chars.append(next_char) # append chosen character
                pointer = pointer[1:] + next_char # update pointer
                next_char = choice(data[pointer]) # choose next character based on new pointer

                if next_char == "*":
                    if len(chars) < MIN_LENGTH or len(chars) > MAX_LENGTH:
                        pointer = "_" * DEGREE
                        chars = []
                        next_char = choice(data[pointer])
                    else: break                    

            name = "".join(chars)
            if name in output: continue
            output.append(name)
            n += 1

        return output

    except Exception as e: print(f"Error: {e}")


def main():
    filedir = os.path.dirname(__file__)
    indir = os.path.join(filedir, INPUT_DATA)
    processed_count = 0
    output = []

    input_files = os.listdir(indir)

    # check for valid existing input files
    processed_exists = False
    for f in input_files:
        if "processed" not in f: continue
        processed_exists = True
        processed_count += 1

        if processed_count > 1:
            print("Please use only one processed data file as input")
            return
        
        infile = Path(os.path.join(indir, f))

    if not processed_exists:
        print("No processed data files found in the input_data/ directory")
        return

    output = markov(infile, output)
    for name in output:
        name = name.capitalize()
        print(f"{name}")

if __name__ == "__main__": main()