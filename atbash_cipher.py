# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Nicolaus Raag

# Programmet atbash_ascii_lowercase.py krypterar och dekrypterar text med
# atbash-chiffret, där bara små bokstäver i det engelska alfabetet byts ut och alla
# andra tecken står kvar. Atbash-chiffret översätter varje bokstav i alfabetet med
# den motsvarande bokstaven på samma position i ett omvänd alfabet så att a blir z
# och z blir a, b blir y och y blir b och så vidare. Det är ett gammal chiffer som
# redan användes i den hebreiska biblen och vars namn kommer från det hebreiska
# alfabetet, då första bokstaven Aleph (א) byts med sista bokstaven Tav (ת) [därav
# AT-] och andra bokstaven Beth (ב) med nästsista Shin (ש) [därav -BaSH].
#
# Programmet atbash_ascii_lowercase.py har ett enkelt användargränssnitt: Det läser
# in texten från filen in_message.txt som ska ligga i samma mapp därifrån programmet
# körs (vilket inte måste vara mappen där programmet själv befinner sig i). Texten
# kan antingen vara okrypterad eller krypterad enligt atbash-chiffret. Programmet
# skapar då en ny fil, out_message.txt, som innehåller då texten från in_message.txt
# antingen i chiffrerad eller  ochiffrerad form, beroende på vad in_message.txt
# innehöll.
# NB: Eftersom atbash är en självinverserande chiffer fungerar programmet (och
# funktionen atbash_cypher_engine()) både för chiffrering och dechiffrering beroende
# på om in_message.txt innehåller en chiffrerad text eller en ochiffrerad text.

from string import ascii_lowercase as abc
from string import ascii_uppercase as abc_up
from string import ascii_letters
from njrgu import zip_strings

def atbash_cipher_engine(note):
    # Definiera översättningstabell (translation table) för atbash-chiffret för
    # endast små bokstäver. Använd strängmetoden str.maketrans(from, to) för att
    # mappa små bokstäver i det engelska alfabetet (lagrat i variabeln
    # ascii_lowercase som tillhandahålls av modulen "string" till dess omvända
    # ordning (genom att använde en slice som går bakåt ett steg i taget (-1) fån
    # slutet till början [::-1]
    zyx = abc[::-1]
    zyx_up = abc_up[::-1]
    abc_both_sv = zip_strings(abc + "åaö", abc_up + "ÅÄÖ")
    zyx_both_sv = zip_strings("öäå" + zyx, "ÖÄÅ" + zyx_up)

    #atbash_table = str.maketrans(abc,
    #                             zyx)
    atbash_table = str.maketrans(abc_up,
                                 zyx_up)
    #atbash_table = str.maketrans(abc + "åäö",
    #                             "öäå" + zyx)
    #atbash_table = str.maketrans(abc_both_sv,
    #                             zyx_both_sv)

    # Använd översättningstabellen atbash_table på meddelandet (note) och returnera
    # värdet
    return(note.translate(atbash_table))

# Läs meddelandet från en fil (in_message.txt)
with open('in_message.txt', 'r', encoding='utf-8') as f:
    in_note = f.read()

# Dechiffrera/chiffrera meddelandet med funktionen atbash_cipher_engine()
out_note = atbash_cipher_engine(in_note)

# Skriv ut det (de)chiffrerade meddelandet till skärmen
print(out_note)
# ... och till en fil (out_message.txt)
with open('out_message.txt', 'w', encoding='utf-8') as f:
    f.write(out_note)


# Tester
def test_atbash_cipher_engine():
    assert atbash_cipher_engine('abba') == 'öääö'
    assert atbash_cipher_engine('ABBA') == 'ÖÄÄÖ'
    assert atbash_cipher_engine('Örr eoil äbky bly äyropw jo ik!') == 'All your base are belong to us!'
    #assert atbash_cipher_engine('Aoo blfi yzhv ziv yvolmt gl fh!') == 'All your base are belong to us!'
    #assert atbash_cipher_engine('Wv droo mlg ivgfim blfi wzgz fmovhh blf trev fh $50.') == 'We will not return your data unless you give us $50.'
    #assert atbash_cipher_engine('Resistance is futile!') == 'Rvhrhgzmxv rh ufgrov!'
