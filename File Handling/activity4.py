file1 = input("Enter the name of the first file: ")
file2 = input("Enter the name of the second file: ")

f1 = open(file1,'r')
f2 = open(file2,'r')

print("Original content of first file:",f1.read())
print("Original content of second file:",f2.read())

f1.close()
f2.close()

f1 = open(file1, 'a')
f2 = open(file2, 'r')

f1.write(f2.read())

f1.close()
f1 = open(file1, 'r')
f1.seek(0)
f2.seek(0)

print("Contents of first file after append:", f1.read())
print("contents of second file after append:",f2.read())

f1.close()
f2.close()