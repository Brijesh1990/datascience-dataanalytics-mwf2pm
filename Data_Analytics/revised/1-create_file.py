file=open("list.txt","w")
if file.mode=="w":
    txt="hey i am using python list it is mutable and stored data using[]"
    print(file.write(txt))
    print("file successfully created")