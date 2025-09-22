# write a python program to find all occurrences of “India” in given string ignoring the case.

def find_occurrences(text):
    occurrences = text.lower().count("india")
    return occurrences

# Example usage
text = "India is a country in South Asia. India is the second most populous country in the world, with a population of over 1.3 billion people. India is known for its rich cultural heritage, including traditional dances, music, and arts. India is also known for its diversity, with a vast array of religions, languages, and cultures. India is a great place."

occurrences = find_occurrences(text)
print("Number of occurrences of 'India':", occurrences)