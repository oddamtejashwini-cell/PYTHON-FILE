#writing data to a file:
f = open("data.txt","w")
f.write("hello,python!/n")
f.close()

#writelines:
f = open ("data.txt","w")
f.writelines(["line1/n","line2/n","line3/n"])
f.close()

#reading data from a file:
f = open("data.txt","r")
print(f.read())
print(f.read(5))
f.close()

#readline:
f = open("data.txt","r")
print(f.readline())
print(f.readline())
f.close

f = open("data.txt","r")
lines = f.readlines()
print(lines)
f.close()

#random access file operations:
f = open("data.txt","r")
print(f.read(5))
print("pointer at:",f.tell())
f.seek(0)
print(f.read(5))
f.close