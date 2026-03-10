text = input("Введите текст: ")
text.lower()
punctuation = [".", ",", "!", "?"]
for i in punctuation:
     text.replace("",i)
words = text.split(" ")
print(words)
text="Сова сову зовёт"
words_unique_dict = {}
for item in words:
    if item in words_unique_dict:
     words_unique_dict[item] +=1
else:
     words_unique_dict[item] =1
unique_count = len(words_unique_dict)
print(unique_count)

text=input()
word=text.split()
word_frequency = {}
for i in word_frequency:
    word = word.lower()
    if word in word_frequency:
        word_frequency[word] += 1
    else:
        word_frequency[word] = 1
print(word_frequency)
