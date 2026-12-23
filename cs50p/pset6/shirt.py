import os
import sys
from PIL import Image, ImageOps


def main():
    infile, outfile = get_arguments()
    make_shirt(infile, outfile)


def get_arguments():
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")
    elif len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif (sys.argv[1].lower().endswith(".png") or sys.argv[1].lower().endswith(".jpg") or sys.argv[1].lower().endswith(".jpeg")):
        sys.exit("Invalid input")
    elif (sys.argv[2].lower().endswith(".png") or sys.argv[2].lower().endswith(".jpg") or sys.argv[2].lower().endswith(".jpeg")):
        sys.exit("Invalid output")
    
    elif not (
              (sys.argv[1].lower().endswith(".jpg") and sys.argv[2].lower().endswith(".jpg")) 
              or 
              (sys.argv[1].endswith(".png") and sys.argv[2].endswith(".png"))
              or
              (sys.argv[1].endswith(".jpeg") and sys.argv[2].endswith(".jpeg"))
              ):
        sys.exit("Input and output have different extensions")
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