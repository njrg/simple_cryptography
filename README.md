# Simple Cryptography

Some classical simple pen-and-paper cryptographic functions implemented in Python.

Right now there are:

- `atbash_cipher.py`
- `caesar_cipher.py`
- `vigenere_cipher.py`

## Atbash

- An implementation of the “biblical” Atbash cipher, which maps the first letter of
  the alphabet (Hebrew Aleph/א) to the last (Hebrew Tav/ת), the second letter (Hebrew
  Beth/ב) to the second-to-last (Hebrew Shin/ש), and so on.
- Usage: 
    - The script reads the text from an input file `in_message.txt` and writes the
      de-/encrypted output to an output file `out_message.txt`.
    - Because the Atbash cipher is self-inverting, the script works the same way for
      both encrypting and decrypting text. The input file will simply be encrypted if
      it contains plaintext and decrypted if it contains ciphertext.
    - The script uses the `zip_strings` function from my
      [njrgu repository](https://github.com/njrg/njrgu); you can get it there.

## Caesar Cipher

- The Caesar cipher is a simple code where each letter in a message is shifted a
  fixed number of places in the alphabet, like turning A into D by moving three steps
  forward.
- Usage:
  - Just run the script; it will prompt you for the shift number and the text to
    encrypt or decrypt.
  - The script both encrypts and decrypts the input text and writes both versions to
    the screen; just pick the one you want.

## Vigenère Cipher

- The Vigenère cipher is a method of encryption that uses a keyword to shift each
  letter of the plaintext by a different amount.
- Unlike the Caesar cipher, it uses multiple substitution alphabets, making it harder
  to break with simple frequency analysis.
- Usage:
    - The script prompts for an alphabetical keyword, whether you want to [d]ecrypt
      or [e]ncrypt, and the input text (ciphertext or plaintext).
    - The text is then either encrypted or decrypted (according to the chosen mode)
      using the provided keyword.
    - The output is written to the screen.

## Todo

- A common user interface for all scripts
- See [TODO.md](TODO.md)

## License

MIT — see [LICENSE](LICENSE)
