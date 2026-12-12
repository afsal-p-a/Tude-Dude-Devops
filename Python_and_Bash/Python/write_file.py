# Write to a File

content = "Hello! This file was created using Python.\nThis is a simple file handling example."

with open("sample.txt", "w") as file:
    file.write(content)

print("Content written to sample.txt")
