# The Vigenère De- and Encryption Engine
# Set encryption as standard mode
def vigenere(text, keyword, decrypt=False):
    result = []
    # Make sure keyword consists of lower case letters only
    keyword = keyword.lower()
    key_len = len(keyword)
    key_index = 0

    # Shift each character in accordance with keywords letter position
    # - Shift only letters, numbers/special characters remain untouched
    # - Shift is calculated by ascii code of the keyword letter with ascii-code for
    #   the letter a distracted (so a gets 0, b 1 and so on
    # - The modulo key length makes sure that the calculation restarts with the first
    #   letter of the keyword (key index 0) after the last letter was reached
    # - When decrypting the shift is subtracted instead of added
    for char in text:
        if char.isalpha():
            shift = ord(keyword[key_index % key_len]) - ord('a')
            if decrypt:
                shift = -shift
            base = ord('A') if char.isupper() else ord('a')
            
            result.append(chr((ord(char) - base + shift) % 26 + base))
            key_index += 1
        else:
            result.append(char) # non-alphabetic characters remain untouched

    return ''.join(result)


keyword = input("Enter keyword: ")
# Make sure the keyword consists only of alphabetical letters, both upper- and
# lowercase are allowed here but will be converted to lower case in the
# vigenere-function
while not keyword.isalpha():
    print("Keyword must contain only letters.")
    keyword = input("Enter keyword: ")

# Chose whether the given text should be decrypted or encrypted
mode = input("Encrypt or decrypt? (e/d): ").strip().lower()
# Make sure we get a valid answer
while mode not in ('e', 'd'):
    mode = input("Please enter 'e' to encrypt or 'd' to decrypt: ").strip().lower()

text = input("Enter text: ")
# set decrypt to true if "d" was chosen
decrypt = mode == 'd'

output = vigenere(text, keyword, decrypt)
print("Result:", output)
