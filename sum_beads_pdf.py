import os
import sys
import time
import pdfplumber
import argparse

parser = argparse.ArgumentParser(description="Count beads exported from Beadifier.")

parser.add_argument("inputs", nargs="+", help="Input PDF files or directories")
parser.add_argument('--verbose', '-v', action='store_true', help='Enable verbose output')
parser.add_argument("-o", "--output", type=str, help="Output directory and/or name for the CSV file")

def get_beads_from_pdf(pdf_file):
    curBeads = {}
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages[1:]: #Skip the first page (Board layout)
            text = page.extract_text()
            if text:
                for line in text.splitlines():
                    if line == "0 - 0": #Line that indicates the end of the bead list
                        return curBeads
                    bead, count = line.strip().split(" ")
                    curBeads[bead] = curBeads.get(bead, 0) + int(count)
    return curBeads

def process_pdf_file(pdf_file):
    pdf_beads = get_beads_from_pdf(pdf_file)
    for bead, count in pdf_beads.items():
        beads[bead] = beads.get(bead, 0) + count
    print_verbose("Processed " + pdf_file)

def print_verbose(message):
    if args.verbose:
        print(message)

def checkPDFextension(file):
    filename = file.lower()
    if filename.endswith(".pdf"):
        return True
    else:
        return False

args = parser.parse_args()

for x in args.inputs:
    if not os.path.exists(x):
        print("File or folder does not exist: " + x)
        sys.exit(1)
    if os.path.isfile(x):
        if not checkPDFextension(x):
            print("File is not a pdf file: " + x)
            sys.exit(1)
    elif os.path.isdir(x):
        for file in os.listdir(x):
            if not checkPDFextension(file):
                print_verbose(file + " is not a pdf file, skipping.")

beads = {}
for input in args.inputs:
    if os.path.isfile(input) and checkPDFextension(input):
        process_pdf_file(input)
    if os.path.isdir(input):
        for file in os.listdir(input):
            if checkPDFextension(file):
                process_pdf_file(os.path.join(input, file))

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