import os

file=open("customers-500000.csv", "r")

def generator(wholeFile):
    for line in wholeFile:
        yield line

LineWiseFile=generator(file)
for i in range(20):
    print(next(LineWiseFile))

file.close()    