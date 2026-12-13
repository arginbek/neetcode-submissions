def print_string_characters(word1: str, word2: str) -> None:
    print_single_string_characters(word1)
    print_single_string_characters(word2)

def print_single_string_characters(word: str):
    for char in word:
        print(char)


# do not modify below this line
print_string_characters("Hello, World!", "Good Job!")
