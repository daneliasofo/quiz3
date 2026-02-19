def string_lengths(strings):
    lengths = []
    
    for word in strings:
        lengths.append(len(word))
    
    return lengths


words = ["python", "java", "c++"]
print(string_lengths(words))
