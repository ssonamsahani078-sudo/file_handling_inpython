import os

"""file=open("text.txt","r")
print(file.read())
file.close()"""

"""file=open("text.txt","w")
file.write("hello word")
file.close()"""

'''file=open("text5.txt","a")
file.write(" aditi")
file.close()'''

'''file=open("text3.txt","x")
file.write("hello")
file.close()'''

'''file=open("task.py","w")
file.write("for i in range(1,11):print(i)")
file.close()'''

'''for i in range(1,11):
    file=open(f"test{i}.txt","x")
    file.write(f"this is file number={i}")
    file.close()
print("file created successfully")'''

'''for i in range(1,11):
    file=open("file"+str(i)+".txt","x")
    file.write("this is file number"+str(i))
    file.close()
print("file created successfully")'''


"""print(os.remove("file1.txt"))"""

'''for i in range(1,11):
    filename=f"file{i}.txt"
    print(os.remove(filename))'''

 
  
  







