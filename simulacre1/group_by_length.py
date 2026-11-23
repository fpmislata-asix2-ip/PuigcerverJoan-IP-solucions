import re

def group_by_len(words):
    word_dict = {}

    for w in words:
        l = len(w)
        if l not in word_dict:
            word_dict[l] = [w]
        else:
            word_dict[l].append(w)

    return word_dict


def print_word_group(word_dict):
    for l, words in sorted(word_dict.items()):
        print(f"{l}: {words}")


if __name__ == "__main__":
    text = input()
    text = text.lower()

    symbols = ",!.?-_"
    for s in symbols:
        text = text.replace(s, "")

    # text = re.sub("[^a-z ]", "", text)

    words = text.split()

    word_dict = group_by_len(words)
    print_word_group(word_dict)