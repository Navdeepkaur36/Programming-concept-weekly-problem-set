import sys
import os

def main():
    
    if len(sys.argv) != 2:
        sys.exit()

    filename = sys.argv[1]

    
    if not filename.endswith(".py"):
        sys.exit()

    
    if not os.path.isfile(filename):
        sys.exit()

    loc = 0

    try:
        with open(filename, "r") as file:
            for line in file:
                stripped = line.strip()

                # Skip blank lines
                if stripped == "":
                    continue

                if line.lstrip().startswith("#"):
                    continue

                loc += 1

    except OSError:
        sys.exit()

    print(loc)

if __name__ == "__main__":
    main()