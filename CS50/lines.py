import sys

if len(sys.argv) == 1:
    sys.exit("Too few command-line arguments")

if len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")

file = sys.argv[1]

if not file.endswith(".py"):
    sys.exit("Not a Python file")

try:
    folder_name = file.split(".")[0]
    #file_path = f"../{folder_name}/{file}"
    #with open(file_path,"r") as f:
    with open(file,"r") as f:
        count = 0
        for row in f:
            if row.strip() != "" and not row.strip().startswith("#"):
                count += 1

except FileNotFoundError:
    sys.exit("File does not exist")

else:
    print(count)
