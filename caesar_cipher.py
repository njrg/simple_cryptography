def caesar_cipher(text, shift):
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return ''.join(result)

shift = int(input("Enter shift number: "))
text = input("Enter text to encode: ")

print("Encoded:", caesar_cipher(text, shift))
print("Decoded:", caesar_cipher(text, -shift))
