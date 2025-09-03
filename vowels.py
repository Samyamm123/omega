
name = "hello world"
for x in name:
    print (x)

name = "Hello World"
vowels = 0
consonants = 0
name2 = name.lower()
name3 = name2.replace(" ","" )
for x in name3:
    if x == "a" or x == "e" or x == "i" or x == "o" or x =="u":
        print (x, "is a vowel")
        vowels = vowels + 1
    else :
        print (x,"is a consonant")
        consonants = consonants + 1
print ("Total number of vowels=",vowels)
print("Total number of consonants=",consonants)



