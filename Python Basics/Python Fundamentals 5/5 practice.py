
# Q search the word python in the file and line number

data = True
line = 1

with open("D:\AI-Ml\Python lectures\Python Fundamentals 5\sample.txt", "r") as f:
    while data:
        data = f.readline()
        if("python" in data):
            print(f"word found at line {line}")
            break

        line += 1