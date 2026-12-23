import os
import sys
from PIL import Image, ImageOps


def main():
    infile, outfile = get_arguments()
    make_shirt(infile, outfile)


def get_arguments():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    valid = (".jpg", ".jpeg", ".png")
    in_ext = os.path.splitext(sys.argv[1])[1].lower()
    out_ext = os.path.splitext(sys.argv[2])[1].lower()

    if in_ext not in valid:
        sys.exit("Invalid input")
    if out_ext not in valid:
        sys.exit("Invalid output")
    if in_ext != out_ext:
        sys.exit("Input and output have different extensions")
    return sys.argv[1], sys.argv[2]
    


def make_shirt(infile, outfile):
    try:
        photo = Image.open(infile)
    except FileNotFoundError:
        sys.exit("Input does not exist")

    shirt = Image.open("shirt.png")
    photo = ImageOps.fit(photo, shirt.size)
    photo.paste(shirt, shirt)
    photo.save(outfile)


if __name__ == "__main__":
    main()