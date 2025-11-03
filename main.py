
sen = input("Text: ")
word = 1.0
letter = 0.0
sentence = 0.0
for i in sen:
    if i == ' ':
        word += 1
    elif i == '.' or i == '?' or i == '!':
        sentence += 1
    elif i.isalpha():
        letter += 1


grade = round(0.0588*letter/word*100 - 0.296 * sentence/word*100 - 15.8)

if grade <= 1:
    print("Before Grade 1 ")
elif grade >= 16:
    print("Grade 16+")
else:
    print(f"Grade {grade}")
