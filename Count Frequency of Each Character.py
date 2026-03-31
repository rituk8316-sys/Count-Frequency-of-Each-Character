# Count frequency of each character in a string

def count_frequency(s):
    freq = {}

    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1

    return freq


# Example usage
string = "programming"
result = count_frequency(string)

# Printing result
for key, value in result.items():
    print(key, ":", value)
