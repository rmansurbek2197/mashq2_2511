sentence = input("Jumla kiriting: ")

words = sentence.split()
code = ""

for w in words:
    code += w[0]

print(code)
