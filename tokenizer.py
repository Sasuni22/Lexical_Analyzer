import re

# Function to take user input
def get_input():
    text = input("Enter expression: ")
    return text


# Function to remove whitespace characters
def remove_whitespace(text):
    return text.replace(" ", "")


# Function to tokenize the cleaned string
def tokenize(text):

    # Token patterns using regular expressions
    token_specification = [
        ('NUMBER', r'\d+'),     
        ('IDENTIFIER', r'[a-zA-Z]+'),  
        ('ASSIGN', r'='),          
        ('PLUS', r'\+'),           
    ]

    tokens = []
    position = 0

    while position < len(text):

        match = None

        # Check token pattern
        for token_type, pattern in token_specification:

            regex = re.compile(pattern)
            match = regex.match(text, position)

            if match:
                value = match.group(0)
                tokens.append((token_type, value))
                position = match.end()
                break

        # Error handling for unexpected characters
        if not match:
            print(f"Error: Unexpected character '{text[position]}' at position {position}")
            position += 1

    return tokens


# Main program
def main():

    # Step 1: Get input
    text = get_input()

    # Step 2: Remove whitespace
    cleaned_text = remove_whitespace(text)

    # Step 3: Tokenize the cleaned string
    tokens = tokenize(cleaned_text)

    # Step 4: Display tokens
    print("Tokenized Output:")
    print(tokens)


if __name__ == "__main__":
    main()