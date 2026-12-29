def countFile():
    f = open("story.txt", "r")
    lines = 0  
    words = 0
    characters = 0

    for line in f:
        lines += 1  
        words += len(line.split())
        characters += len(line)

    f.close()
    print("number of lines:", lines)
    print("number of words:", words)
    print("number of characters:", characters)


countFile()

