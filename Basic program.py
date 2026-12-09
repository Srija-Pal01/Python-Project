#def add():
   # x=10
   # y=20
    #z=x+y
    #print(z)
#add()
#def sub():
    #x=50
   # y=20
   # z=x-y
    #print(z)
#sub()
#def printname():
 #   name="Srija"
  #  print(name)
#printname()
#def printboolean():
 #   boolean=True
  #  print(boolean)
   # boolean=False
    #print(boolean)
#printboolean()
#def printevenorodd():
   # x=10
   # if x%2==0:
   #     print("Even")
  #  else:
    #    print("Odd")
#printevenorodd()
#def printpositiveornegative():
 #   x=-40
  #  if x>0:
   #     print("Positive")
    #else:
     #   print("Negative")
#printpositiveornegative()
#def printaverage():
 #   x=10
  #  y=20
   # z=30
    #total=x+y+z
    #average=total/3
    #print(average)
#printaverage()
#def printleapyear():
 #   x=2004
    #if x%4==0 and x%100!=0 or x%400==0:
     #   print("leap year")
    #else:
     #   print("No leap year")
#printleapyear()
#def printgreatestnumber():
 #   x=300
  #  y=402
   # z=50
    #if x>y>z:
     #   print("x is the greatest number")
    #if x<y>z:
     #   print("y is the greatest number")
    #else:
     #   print("z is the greatest number")
#printgreatestnumber()
#thislist = ("apple", "pineapple", "strawberry", "lime", "mango")
#print(thislist)
#thislist = ("apple", "strawberry", "banana", "lime", "cherry")
#for x in thislist:
 #   print(x)
#for i in range(len(thislist)):
 #print(thislist[i])
#def printthislist():
 #   thislist = (1,2,3,4,5)
  #  print(thislist[-1])
#printthislist
def printlargestnumber():
    thislist = [45, 89, 67, 31]
    max = -1
    for i in range(len(thislist)):
        if thislist[i] > max:
            max = thislist[i]
    print(max)
#printlargestnumber()
def printminimumnumber():
    thislist = [30,28,56,14,46,68]
    min = 9999999999
    for i in range(len(thislist)):
        if thislist[i] < min :
            min = thislist[i]
    print(min)
#printminimumnumber()
def printtotal():
    thislist = [60, 70, 80, 90]
    #total = sum(thislist)
    #print("Sum of thislist", total)
    total = 0
    for i in thislist :
        total = total + i
    print("The sum of the elements in thislist", total)
#printtotal()
def printoddevennumbers():
    thislist = [78, 61, 40, 12]
    odd = 0
    even = 0
    for i in thislist :
        if i % 2 == 0:
            even= even+1
        else:
            odd= odd+1
    print("Even", even)
    print("Odd", odd)
#printoddevennumbers()
def printpositivenegativenumber():
    thislist = [-30,29,87,-56,14,-78]
    positive = 0
    negative = 0
    for i in thislist :
        if i>0:
            positive= positive+1
        else:
            negative= negative+1
    print("Positive", positive)
    print("Negative", negative)
#printpositivenegativenumber()
def printnumber():
    thislist = [10, 30, 67, 54, 78, 23]
    num = thislist
    for i in thislist :
        if num in thislist :
            num = num+1
    print("number", num)
printnumber()







