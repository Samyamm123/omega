x=0
while x <= 10:
    print (x)
    x += 1

while True:
    num = int(input("Enter any number , press 0 to exit"))
    if num == 0:
        print ("Breaking from loop") 
        break #break stops the loop
    print ("the number inputted is:",num) # break pachi no need else as break only works when condition works

for x in range(10):
    if x == 5 :
        continue
    print (0)
        