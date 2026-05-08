def load_words(filename="word_list.txt"):
    """Load words from a file, one word per line."""
    with open(filename, "r") as f:
        words = [line.strip().lower() for line in f if line.strip()]
    return words


def is_valid_word(word, word_list):
    """Check if a word is a valid 5-letter word in the word list."""
    if len(word) != 5:
        return False
    return word.lower() in word_list


def evaluate_guess(secret_word, guess):
    """
    Evaluate a guess against the secret word.
    
    Returns a list of 5 color codes:
    - 'G' for green (correct letter in correct position)
    - 'Y' for yellow (correct letter in wrong position)
    - 'X' for grey/gray (invalid/unused letter)
    
    Handles duplicate letters correctly: if secret has one 'E' and guess has two 'E's,
    only one will be marked as yellow/green.
    """
    secret = secret_word.lower()
    guess_lower = guess.lower()
    
    result = ['X'] * 5
    secret_counts = {}
    
    # Count letters in secret word
    for char in secret:
        secret_counts[char] = secret_counts.get(char, 0) + 1
    
    # First pass: mark correct positions (green)
    for i in range(5):
        if guess_lower[i] == secret[i]:
            result[i] = 'G'
            secret_counts[guess_lower[i]] -= 1
    
    # Second pass: mark yellow letters (correct letter, wrong position)
    for i in range(5):
        if result[i] == 'X':
            char = guess_lower[i]
            if secret_counts.get(char, 0) > 0:
                result[i] = 'Y'
                secret_counts[char] -= 1
    
    return result
