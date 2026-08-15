# write a function called findLongestSubstring, which accepts a string and returns the length of the longest substring with all distinct characters.
def find_longest_substring(string):
    start = 0
    max_count = 0
    last_seen = {}

    for idx, char in enumerate(string):
        if char in last_seen and last_seen[char] >= start:
            start = last_seen[char] + 1
        last_seen[char] = idx
        max_count = max(max_count, idx - start + 1)

    return max_count


def find_longest_substring_test():
    try:
        assert(find_longest_substring('') == 0)
        assert(find_longest_substring('rithmschool') == 7)
        assert(find_longest_substring('thisisawesome') == 6)
        assert(find_longest_substring('thecatinthehat') == 7)
        assert(find_longest_substring('bbbbbb') == 1)
        assert(find_longest_substring('longestsubstring') == 7)
        assert(find_longest_substring('abaac') == 2)
        assert(find_longest_substring('abba') == 2)
        assert(find_longest_substring('dvdf') == 3)
        print("Test Passed")
    except AssertionError:
        print("Test Failed")


find_longest_substring_test()
