#printthislist
def printthislist():
    thislist = ["apple", "banana", "strawberry", "mango"]
    for i in thislist:
        print(i)
#printthislist()
def printlargestnumber():
    thislist = [80, 64, 42, 36]
    max = -1
    for i in thislist:
        if i> max:
            max = i
    print(max)
#printlargestnumber()
def printminimumnumber():
    thislist = [50, 76, 54, 19]
    min = 9999999
    for i in thislist:
        if i <min:
            min = i
    print(min)
#printminimumnumber()
def printtotal():
    thislist = [50,70,40,10]
    total = sum(thislist)
    print("Sum of thislist", total)
    total = 0
    for i in thislist:
        total = total + 1
    print("The sum of the elements in thislist", total)
#printtotal()
def printoddevennumbers():
    thislist = [-34, 50, -12, 57, -45, 29]
    odd = 0
    even = 0
    for i in thislist:
        if i%2 == 0:
            even= even+1
        else:
            odd = odd+1
    print("even", even)
    print("odd", odd)
#printoddevennumbers()
def printpositivenegativenumber():
    thislist = [-40, 50, -30, 10, -60, 70]
    positive = 0
    negative = 0
    for i in thislist:
        if i>0:
            positive= positive+1
        else:
            negative= negative+1
    print("Positive", positive)
    print("Negative", negative)
#printpositivenegativenumber()
def printsearchnumber():
    thislist = [40, 20, 10, 80]
    number = int(input("Enter a number"))
    flag = False
    for i in thislist:
        if i == number:
            flag = True
    if flag == True:
        print("Number is present in thislist")
    else:
        print("Number is not present in thislist")


printsearchnumber()