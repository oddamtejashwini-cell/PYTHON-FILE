a=int(input("enter frist side"))
b=int(input("enter second side"))
c=int(input("enter third side"))

if a==b==c:
    print("equilateral triangle")
if a!=b==c:
    print("isoseles triangle")
if a!=b!=c:
    print("scalar triangle")