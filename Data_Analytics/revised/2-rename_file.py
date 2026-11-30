import os 
path="list.txt"

res=os.rename(path,"list_examples.txt")
print("files successfully renamed",res)
