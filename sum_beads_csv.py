import sys
import os
import time

beads = {}

def process_csv_file(csv_file):
    with open(csv_file, 'r') as f:
        for x in f:
            bead, count = x.strip().split(",")
            beads[bead] = beads.get(bead, 0) + int(count)
    print("Processed " + csv_file)

if not sys.argv[1:]:
    print("Please provide csv file(s), or folder of csv files, as an argument.")
    sys.exit(1)

for x in sys.argv[1:]:
    if not os.path.exists(x):
        print("File or folder does not exist.")
        sys.exit(1)
    if os.path.isfile(x):
        if not x.endswith(".csv"):
            print("File is not a csv file.")
            sys.exit(1)
    elif os.path.isdir(x):
        for file in os.listdir(x):
            if not file.endswith(".csv"):
                print("Folder contains a non-csv file.")
                sys.exit(1)

for input in sys.argv[1:]:
    if os.path.isfile(input):
        process_csv_file(input)
    if os.path.isdir(input):
        for file in os.listdir(input):
            process_csv_file(os.path.join(input, file))

if not os.path.exists("output"):
    os.mkdir("output")

curTime = time.strftime("%Y%m%d-%H%M%S", time.localtime())
fileName = "output/output_" + curTime + ".csv"
with open(fileName, 'w') as f:
    for bead, count in beads.items():
        f.write(f"{bead},{count}\n")

print("Bead counts have been summed and saved to " + fileName)