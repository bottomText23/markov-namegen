from sys import argv
from pathlib import Path
import os
import json
from scraper import scrape


INPUT_DIR = "input_data" # files in this directory are read for input data
OUTPUT_DIR = "input_data" # processed data will go in this directory
SUFFIX = "_names.json" # valid suffix used by data files
DEGREE = 2


def process(infile, output):
    try:
        data = json.loads(
            infile.read_text()
        )

        for name in data:
            name = "_" * DEGREE + name.lower() + "*"
            name_chars = list(name)
            curr = name_chars[:DEGREE]
            name_chars = name_chars[DEGREE:]

            while len(name_chars) > 0:
                curr = "".join(curr)
                if curr not in output:
                    output[curr] = []
                successor = name_chars.pop(0)
                output[curr].append(successor)

                curr = list(curr)
                curr.pop(0)
                curr.append(successor)

        return output
    
    except Exception as e:
        print(f"Error: {e}")


def check_input(input_files):
    for f in input_files:
        if "names" not in f: continue
        return True


def main():
    filedir = os.path.dirname(__file__)
    indir = os.path.join(filedir, INPUT_DIR)
    outdir = os.path.join(filedir, OUTPUT_DIR)
    demonyms = []
    gendarg = None
    output = {}

    # check for valid gender argument
    if len(argv) > 1:
        if argv[1] not in ["m", "f"]:
            print("Please select a valid gender (m or f) or leave the argument blank for unisex names.")
            return
        else: gendarg = argv[1]

    input_files = os.listdir(indir)

    # check for valid existing input files
    if not check_input(input_files):
        scrape()
        input_files = os.listdir(indir)
        if not check_input(input_files): return

    for entry in input_files:

        # get the name gender of the file
        if entry.startswith("m_"):
            file_gender = "m"
        elif entry.startswith("f_"):
            file_gender = "f"

        if gendarg and file_gender != gendarg:
            continue

        # get the name demonym of the file
        if entry.endswith(SUFFIX):
            file_demonym = entry.removesuffix(SUFFIX)
            file_demonym = file_demonym.removeprefix(file_gender + "_")
            if file_demonym not in demonyms:
                demonyms.append(file_demonym)

        infile = Path(os.path.join(indir, entry))
        output = process(infile, output)

    filename = f"{"_".join(demonyms)}_processed.json"
    if gendarg: filename = "_".join([gendarg, filename])
    outfile = Path(os.path.join(outdir, filename))
    outfile.write_text(
        json.dumps(
            output,
            indent=2,
            ensure_ascii=False
        )
    )

if __name__ == "__main__": main()