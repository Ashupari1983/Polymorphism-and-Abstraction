file = open('abc.txt')

counter = 0

content = file.read()

colist = content.split('\n')

for i in colist:
    if i:
        counter +=1

print("The no. of lines in the file =",counter)