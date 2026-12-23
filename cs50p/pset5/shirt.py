import os
import sys
from PIL import Image, ImageOps


def main():
    infile, outfile = get_arguments()
    make_shirt(infile, outfile)


def get_arguments():
    if len(sys.argv) > 3:
        sys.exit("Too many arguments")
    elif len(sys.argv) < 3:
        sys.exit("Too few arguments")
    elif not ((sys.argv[1].endswith(".jpg") and sys.argv[2].endswith(".jpg")) or (sys.argv[1].endswith(".png") and sys.argv[2].endswith(".png"))):
        sys.exit("File name doesn't match")
    else: 
        return (sys.argv[1], sys.argv[2])
    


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