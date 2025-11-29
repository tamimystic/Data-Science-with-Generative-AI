import os
import shutil

path=input("Enter the path: ")
files=os.listdir(path)
print(files)
print("********************************************************************************************************************")

for file in files:
    filename,extension=os.path.splitext(file)
    print(filename,extension)
    print("------------------------------------------------------------------")
    extension=extension[1:]
    print(extension)
    print(path+"/"+extension)
    print("------------------------------------------------------------------")
    print(path+"/"+file)
    print("********************************************************************************************************************")

    if os.path.exists(path + "/" + extension):
        shutil.move(path + "/" + file, path + "/" + extension + "/" + file)

    else:
        os.makedirs(path + "/" + extension)
        shutil.move(path + "/" + file, path + "/" + extension + "/" + file)
