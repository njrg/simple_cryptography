import string

def decipher_engine(note):
    # Define translation table for atbash cipher for lowercase alphabet only
    atbash_table = str.maketrans(string.ascii_lowercase, string.ascii_lowercase[::-1])

    return(note.translate(atbash_table))

encoded_note = "Vr szi wzglim nvw wrmz plmglfkktrugvi. Gv lhh vm nroqlm pilmli, zmmzih oätth zoog fg kå mägvg!"

deciphered_note = decipher_engine(encoded_note)

print(deciphered_note)


# Testar
def test_decipher_engine():
    assert decipher_engine('abba') == 'zyyz'
    assert decipher_engine('Aoo blfi yzhv ziv yvolmt gl fh!') == 'All your base are belong to us!'
    assert decipher_engine('Wv droo mlg ivgfim blfi wzgz fmovhh blf trev fh $50.') == 'We will not return your data unless you give us $50.'
