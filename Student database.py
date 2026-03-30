h=[]
n=int(input("No.of keys"))
size=int(input("Size of the table"))

for i in range(size):
    h.append(0)

for i in range(n):
    value=input("Enter the value")
    h[value]=value
