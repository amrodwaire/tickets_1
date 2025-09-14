import logging
logging.basicConfig(filename="log.txt", level=logging.INFO)
def write_file():
    with open("grades.txt","w") as f:
        f.write("Ali, A")
    logging.info("Writing file......")
def read_file():
    with open("grades.txt","r") as f:
        grades = f.readlines()
    logging.info("Reading file......")
write_file()
read_file()