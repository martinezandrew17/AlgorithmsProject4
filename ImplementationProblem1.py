# CPSC 335 - Project 4, Algorithm 1: Target Terms or Substrings
# Andrew Martinez
# Finds where each word in B starts inside the string A, then
# reports the indixes and words in the order they appear in A.

def find_first(text, word):
    """Brute-force string match. Returns the first index where word
    starts in text, or -1 if it does not appear."""
    n = len(text);
    m = len(word);
    for i in range(n - m + 1):
        j = 0
        while j < m and text[i + j] == word[j]: # every possible start position
            j += 1
        if j == m: # all m characters matched
            return i
    return -1

def find_targets(A, B):
    """Returns (output_order, output_array) for string A and word list B."""
    found  = [] # list of (index, word) pairs
    for word in B:
        word = word.lower() # spec says all words are lowercase
        idx = find_first(A, word)
        if idx != -1:
            found.append((idx, word))

    # Insertion sort thhe pairs by index
    for i in range(1, len(found)):
        key = found[i]
        j = i - 1
        while j >= 0 and found[j][0] > key[0]:
            found[j + 1] = found[j]
            j -= 1
        found[j + 1] = key

    output_order = [pair[0] for pair in found]
    output_array = [pair[1] for pair in found]
    return output_order, output_array

def main():
    inputs = [
        ("sanoaklandrialtofullertonmarcolongbreacoronamodestoclovissimithousand",
         ["brea", "modesto", "clovis", "corona"]),
        ("marcopolmonafremontrialtofullertonmarcolongfresnochinoclovissimisalinas",
          ["fullerton", "chino", "Fremont", "fresno"]),
        ("torranceoaklandrialtomarcooxnardchinofresnoirvineclovissimiorange",
          ["Oxnard", "irvine", "orange", "marco"]),
    ]

    for num, (A, B) in enumerate(inputs, start = 1):
        order, words = find_targets(A,B)
        print(f"Input {num}: ")
        print(f"  Output_order = {order}")
        print(f"  Output_array = {words}")
        print()

if __name__ == "__main__":
    main()

