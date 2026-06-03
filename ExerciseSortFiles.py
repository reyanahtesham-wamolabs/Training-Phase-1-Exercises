import sys,os
dir=sys.argv
print(dir)
DirectoryToSort="/home/wamo/Training/Core Concepts/Folder"

if  len(dir)>1 :
    if os.path.isdir(dir[1]) :
        DirectoryToSort=dir[1]

os.chdir(DirectoryToSort)

listOfDirFiles=os.listdir()

def generatorForDirFiles(files):
    for i in files:
        yield i

#creating a list of file names
genFiles=generatorForDirFiles(listOfDirFiles)

SetOfDirNames=set({})

for i in genFiles:
    temp=i.split(".")
    if(len(temp)>1):
        SetOfDirNames.add(temp[1])    

for i in SetOfDirNames:
   if not os.path.isdir(i):
       os.mkdir(i)
#    os.rmdir(i)

fileNames=generatorForDirFiles(listOfDirFiles)

for fileName in fileNames:
    temp=fileName.split(".")
    folderName=""
    if(len(temp)>1):
        folderName=temp[1]    
        print(f"{DirectoryToSort}/{fileName}",f"{DirectoryToSort}/{folderName}/{fileName}")
        os.rename(f"{fileName}",f"{folderName}/{fileName}")
