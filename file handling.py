
f = open("demo.txt", "w")
f.write("Hello Python!")
f.close()


'''import os 
os.remove("demofile.txt")


import os 
if os.path_exist("demofile.txt"):
   os.remove("demofile.txt")
else:print("the file does not exist")'''


with open("demofile.txt""r") as f:
    content=f.read();
print("content")