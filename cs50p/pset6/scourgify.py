import csv
import sys


def main():
    infile, outfile = get_arguments()
    students = read_students(infile)
    write_students(outfile, students)


def get_arguments():
    #too many arguments
    if len(sys.argv) > 3:
        sys.exit("Too many arguments")
    elif len(sys.argv) < 3:
        sys.exit("Too few arguments")
    elif not (sys.argv[1].endswith(".csv") or sys.argv[2].endswith(".csv")):
        sys.exit("Not a CSV file")
    else: 
        return (sys.argv[1], sys.argv[2])
        
   
def read_students(path):
    try:
        with open(path, newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        sys.exit(f"Could not read {path}")

def write_students(path, students):
    with open(path, "w", newline="") as csvfile:
        #write the headers first
        writer = csv.DictWriter(csvfile, fieldnames=["first","last","house"])
        writer.writeheader()
        #get the name first
        for student in students:
            lname, fname = student["name"].split(",")
            writer.writerow({"first": fname.strip(), "last":lname.strip(), "house":student["house"]})
   
if __name__ == "__main__":
    main()