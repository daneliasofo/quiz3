def words_starting_with_a(words):
    result = {}
    for word in words:
        if word[0] == 'a':
            result[word] = len(word)
    return result

word_list = ["apple", "banana", "avocado", "kiwi"]
print(words_starting_with_a(word_list))