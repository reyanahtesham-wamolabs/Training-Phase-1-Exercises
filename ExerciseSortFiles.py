import sys,os
dir=sys.argv
DirectoryToSort="/home/wamo/Training/Core Concepts/Folder"

if  len(dir)>1 :
    if os.path.isdir(dir[1]) :
        print("Directory = ",dir[1])
        DirectoryToSort=dir[1]

os.chdir(DirectoryToSort)


listOfDirFiles=os.listdir()

for file in listOfDirFiles:
    temp=file.split(".")
    if(len(temp)>1):
        if not temp[1] in listOfDirFiles:
            os.mkdir(temp[1])
        os.rename(f"{file}",f"{temp[1]}/{file}")



