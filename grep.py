import re


def grep_unique(pattern, filename):
    read = set()
    filename = input("Type your filename: ")
    with open(filename, 'r') as file:
        for line in file:
                match = re.search(r'FLAGPART: (.*)', line)

                if match:
                     content = match.group(1).strip()

                     if content not in read:
                        print(content)
                        read.add(content)

grep_unique('FLAGPART: (.*)', 'input.txt')
                        
                                  
                