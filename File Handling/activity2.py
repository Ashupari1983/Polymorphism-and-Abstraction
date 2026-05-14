file_read = open('abc.txt', 'r')
print("File in reading mode:-")
print(file_read.read())
file_read.close()

file_wrt = open('abc.txt', 'w')
file_wrt.write("File in writing mode:-")
file_wrt.write("This text was added in writing mode.")
file_wrt.close()

file_append = open('abc.txt','a')
file_append.write("File in append mode:- ")
file_append.write("Text added in append mode.")
file_append.close()