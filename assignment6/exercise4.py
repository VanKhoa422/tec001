def word_freq(text):
    words=text.lower().split()
    frequency={}
    for word in words:
        if word in frequency:
            frequency[word]+=1
        else:
            frequency[word]=1
    return frequency
print(word_freq("The fox jumps over the fence"))