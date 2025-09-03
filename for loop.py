#for loop
for x in range(10):
    print("hello world")

for x in range (1,101):
    if (x % 2 == 0):
        print (x)

for x in range(10):
    if (x % 2 == 0):
        print ("even",x)
    else:
        print ("odd",x)

x = int(input("enter a number"))
print (" the multiplication table of ", x , "is" )
for i in range(1, 11):
    print(f"{x} * {i} = {x * i}")

sum_of_even=0
sum_of_odd=0

for x in range(10):
    if x % 2 == 0:
        sum_of_even = sum_of_even + x
        print("even",x)
    else:
        sum_of_odd = sum_of_odd + x
        print("odd",x)

print ("sum of even=", sum_of_even)
print ("sum of odd=",sum_of_odd)

    