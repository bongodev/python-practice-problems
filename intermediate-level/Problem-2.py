# Problem-2: Group Anagrams Together
# Group similar words together in a UI (e.g., tags: ["bat", "tab", "cat", "act"]).
# Output: [["bat", "tab"], ["cat", "act"]]
# Hint: Use a dictionary where sorted word is key.

from collections import defaultdict

def group_anagrams(words):
    anagrams = defaultdict(list)
    for word in words:
        anagrams[''.join(sorted(word))].append(word)
    return list(anagrams.values())

print(group_anagrams(["bat", "tab", "cat", "act"]))
