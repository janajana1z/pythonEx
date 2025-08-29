text = "AI is the future. The future is now."
dic={}

def  count_words(text):
    text = text.lower()

    for char in ",.!?:;":
        text = text.replace(char, "")
    word = text.split()
    for x in word:
       dic[x] = dic.get(x, 0) + 1

    return dic


print(count_words(text))