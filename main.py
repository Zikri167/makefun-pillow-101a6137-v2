import os
import sys

ENTRY = "You roast me under your furnace head, crush me with your calves, then clamp me between your knees all night like a panini nobody ordered."


def write_entry(path):
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w") as handle:
        handle.write(ENTRY + "\n")


def main(argv):
    if len(argv) > 1:
        write_entry(argv[1])
        return
    try:
        write_entry("/output/entry.txt")
    except OSError:
        write_entry(os.path.join(os.getcwd(), "entry.txt"))


if __name__ == "__main__":
    main(sys.argv)
