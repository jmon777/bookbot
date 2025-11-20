def word_count(text):
    words = text.split()
    return len(words)


def char_count(text):
    low = text.lower()
    counts = {}
    for ch in low:
        if ch in counts:
            counts[ch] += 1
        else:
            counts[ch] = 1
    return counts    


def sort_on(dict):
    return dict["num"]

def sort_char_counts(char_dict):
    result_list = []
    
    for character, count in char_dict.items():
        new_dict = {"char": character, "num": count}
        result_list.append(new_dict)
    
    result_list.sort(reverse=True, key=sort_on)
    
    return result_list
