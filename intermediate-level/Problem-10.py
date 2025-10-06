# Problem-10: Most Frequent Word (Excluding Stopwords)
# Analyze blog content and find the most frequent word, excluding common stopwords.
# Hint: Clean punctuations, lowercase all, use Counter.

import re
from collections import Counter

def most_frequent_word(text, stopwords):
    words = re.findall(r'\w+', text.lower())
    filtered = [w for w in words if w not in stopwords]
    counter = Counter(filtered)
    return counter.most_common(1)[0]

if __name__ == "__main__":
    stopwords = {"the", "is", "and", "in", "to", "of"}
    text = "Machine learning is the future and machine learning is powerful"
    print(most_frequent_word(text, stopwords))  # ('machine', 2)
