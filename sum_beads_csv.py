import sys
import os
import time
import argparse

parser = argparse.ArgumentParser(description="Sum bead counts from CSV files.")
parser.add_argument("inputs", nargs="+", help="Input CSV files or directories")
parser.add_argument('--verbose', '-v', action='store_true', help='Enable verbose output')
parser.add_argument("-o", "--output", type=str, help="Output directory and/or name for the CSV file")

def process_csv_file(csv_file):
    with open(csv_file, 'r') as f:
        for x in f:
            bead, count = x.strip().split(",")
            beads[bead] = beads.get(bead, 0) + int(count)
    print_verbose("Processed " + csv_file)

def print_verbose(message):
    if args.verbose:
        print(message)

def checkCSVextension(file):
    filename = file.lower()
    if filename.endswith(".csv"):
        return True
    else:
        return False

args = parser.parse_args()

for x in args.inputs:
    if not os.path.exists(x):
        print("File or folder does not exist: " + x)
        sys.exit(1)
    if os.path.isfile(x):
        if not checkCSVextension(x):
            print("File is not a csv file: " + x)
            sys.exit(1)
    elif os.path.isdir(x):
        for file in os.listdir(x):
            if not checkCSVextension(file):
                print_verbose(file + " is not a csv file, skipping.")

beads = {}
for input in args.inputs:
    if os.path.isfile(input) and checkCSVextension(input):
        process_csv_file(input)
    if os.path.isdir(input):
        for file in os.listdir(input):
            if checkCSVextension(file):
                process_csv_file(os.path.join(input, file))

if not os.path.exists("output"):
    os.mkdir("output")

curTime = time.strftime("%Y%m%d-%H%M%S", time.localtime())
if not os.path.exists("output"):
    os.mkdir("output")
fileName = "output/output_" + curTime + ".csv"

if args.output:
    (path, name) = os.path.split(args.output)
    if name and not name.endswith(".csv"):
        name = name + ".csv"
    if path and not os.path.exists(path):
        os.mkdir(path)
    if path and not name:
        fileName = os.path.join(path, "output_" + curTime + ".csv")
    if name and not path:
        fileName = os.path.join("output/", name)
    if name and path:
        fileName = os.path.join(path, name)

with open(fileName, 'w') as f:
    for bead, count in beads.items():
        f.write(f"{bead},{count}\n")

print("Bead counts have been summed and saved to " + fileName)