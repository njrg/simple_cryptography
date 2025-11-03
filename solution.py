import string

def decipher_engine(note):
    # Definiera översättningstabell (translation table) för atbash-chiffret för endas
    # små bokstäver:
    # Använd strängmetoden str.maketrans(from, to) för att mappa små bokstäver i det
    # engelska alfabetet (lagrat i variabeln ascii_lowercase som tillhandahålls av
    # modulen "string" till dess omvända ordning (genom att använde en slice som går
    # bakåt ett steg i taget (-1) fån slutet till början [::-1]
    atbash_table = str.maketrans(string.ascii_lowercase,
                                 string.ascii_lowercase[::-1])

    # Använd översättningstabellen atbash_table på meddelandet (note) och returnera
    # värdet (dvs. det dekrypterade meddelandet)
    return(note.translate(atbash_table))

# Läs det krypterade meddelandet från en fil (encrypted_message.txt)
with open('encrypted_message.txt', 'r', encoding='utf-8') as encr_file:
    encoded_note = encr_file.read()

# Dechiffrera meddelandet med funktionen decipher_engine()
deciphered_note = decipher_engine(encoded_note)

# Skriv ut det dechiffrerade meddelandet till skärmen
print(deciphered_note)
# ... och till en fil (decrypted_message.txt)
with open('deciphered_message.txt', 'w', encoding='utf-8') as decr_file:
    decr_file.write(deciphered_note)


# Testar
def test_decipher_engine():
    assert decipher_engine('abba') == 'zyyz'
    assert decipher_engine('Aoo blfi yzhv ziv yvolmt gl fh!') == 'All your base are belong to us!'
    assert decipher_engine('Wv droo mlg ivgfim blfi wzgz fmovhh blf trev fh $50.') == 'We will not return your data unless you give us $50.'
