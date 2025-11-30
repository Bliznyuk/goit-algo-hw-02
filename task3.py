def is_symmetric(input_str: str) -> bool:
    """
    Check if brackets are symmetric (properly opened and closed).
    """
    stack = []
    # Mapping of opening and closing brackets
    bracket_map = {")": "(", "}": "{", "]": "["}

    opening_brackets = bracket_map.values()
    closing_brackets = bracket_map.keys()

    for char in input_str:
        # Push opening brackets onto the stack
        if char in opening_brackets:
            stack.append(char)
        # Check if closing bracket matches the last opening bracket
        elif char in closing_brackets:
            if not stack or stack.pop() != bracket_map[char]:
                return False

    # Stack should be empty if all brackets are matched
    return not stack


# Test cases
if __name__ == "__main__":
    # Valid symmetric brackets
    assert is_symmetric("()") == True
    assert is_symmetric("[]") == True
    assert is_symmetric("{}") == True
    assert is_symmetric("()[]{}") == True

    # Nested brackets
    assert is_symmetric("((()))") == True
    assert is_symmetric("[[[]]]") == True
    assert is_symmetric("{{{}}}") == True
    assert is_symmetric("{[()]}") == True

    # Invalid brackets
    assert is_symmetric("(") == False
    assert is_symmetric(")") == False
    assert is_symmetric("(]") == False
    assert is_symmetric("([)]") == False
    assert is_symmetric("{[}]") == False

    # Unmatched brackets
    assert is_symmetric("((()") == False
    assert is_symmetric("())") == False
    assert is_symmetric("}{") == False

    # Empty string
    assert is_symmetric("") == True

    # Brackets with other characters (should ignore non-bracket chars)
    assert is_symmetric("( a + b )") == True
    assert is_symmetric("{ x [ y ] }") == True
