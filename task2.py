from collections import deque
import re


def is_palindrome(input_str: str) -> bool:
    """
    Check if a string is a palindrome.
    """
    # Remove non-alphanumeric characters and convert to lowercase
    cleaned = re.sub(r"\W+", "", input_str).lower()

    # Create deque from cleaned string
    chr_deque = deque(cleaned)

    # Compare characters from both ends
    while len(chr_deque) > 1:
        if chr_deque.popleft() != chr_deque.pop():
            return False

    return True


# Test cases
if __name__ == "__main__":
    # Basic palindromes
    assert is_palindrome("racecar") == True
    assert is_palindrome("madam") == True
    assert is_palindrome("noon") == True

    # Palindromes with spaces and punctuation
    assert is_palindrome("A man, a plan, a canal: Panama") == True
    assert is_palindrome("Was it a car or a cat I saw?") == True
    assert is_palindrome("No 'x' in Nixon") == True

    # Single character and empty-like strings
    assert is_palindrome("a") == True
    assert is_palindrome("") == True
    assert is_palindrome(" ") == True

    # Non-palindromes
    assert is_palindrome("hello") == False
    assert is_palindrome("world") == False
    assert is_palindrome("python") == False

    # Case sensitivity tests
    assert is_palindrome("Racecar") == True
    assert is_palindrome("RaCeCaR") == True

    # Palindromes with numbers and special characters
    assert is_palindrome("A1B2B1A") == True
    assert is_palindrome("12321") == True
    assert is_palindrome("12345") == False
