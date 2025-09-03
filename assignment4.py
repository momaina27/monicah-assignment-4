with open("input.txt" ,"w") as file:
    file.write("i love coding")
    file.write("i finnd python challenging")
    file.write("python can be rewarding")
    file.write("i wish i started learning python earlier")
    file.write("welcome to software engineering")
with open("input.txt", "r") as file:
    contents = file.read()
    word_count = len(contents.split())
    uppercase_contents = contents.upper()
with open("output.txt", "w") as file:
    file.write(uppercase_contents)
    file.write(f"\nTotal number of words: {word_count}\n")
print("SUCCESS the processed data has been written to output.txt")   