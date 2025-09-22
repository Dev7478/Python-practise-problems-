#) Write a python program to find the last position of a substring “Emma” in a given string.

def find_last_position(text, substring):
    return text.rfind(substring)
# Example usage
text = "Emma is a good developer. Emma is a writer"
substring = "Emma"
last_position = find_last_position(text, substring)
print("Last position of 'Emma':", last_position)
