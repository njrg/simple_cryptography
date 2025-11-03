# Uppgift 1

## Bakgrund

Det multinationella företaget Anaconda Industries har nyligen utsatts för en allvarlig
ransomware-attack. Hackarna har lämnat ett kryptiskt meddelande på företagets hemsida,
och det är upp till dig att dechiffrera detta meddelande för att förstå deras krav och
förhoppningsvis kunna återställa företagets data.

## Uppgift

Din första uppgift är att dechiffrera det kryptiska meddelandet som hackarna har lämnat.
Lyckligtvis verkar hackarna inte vara särskilt skickliga på kryptering, och du upptäcker
snabbt att meddelandet har krypterats med en enkel metod.

Meddelandet har krypterats med en variant av en Caesar cipher, där varje liten bokstav i
meddelandet har bytts ut mot bokstaven på samma position i ett bakvänt engelskt alfabet.
Detta innebär att bokstaven 'a' har bytts ut mot 'z', 'b' mot 'y', 'c' mot 'x', och så vidare.
Till exempel blir ordet 'hej' till 'svq', och 'abba' blir 'zyyz'. Stora bokstäver och andra
tecken har inte krypterats och förblir oförändrade i meddelandet.

Skriv en funktion som tar ett krypterat meddelande som argument och returnerar
det dekrypterade meddelandet! Funktionen ska endast dekryptera små bokstäver, medan
stora bokstäver och andra tecken ska förbli oförändrade.

Inlämningen ska bestå både av det dekrypterade meddelandet, och programmet som löser
uppgiften!

## Tips

Kör testerna med kommandot

    uv run pytest solution.py

I standardmodulen `string` finns en variabel `ascii_lowercase`, som innehåller
alla små bokstäver i det engelska alfabetet.

        import string
        print(string.ascii_lowercase)

Det är fritt fram att importera moduler från standardbiblioteket, och att skapa så
många hjälpfunktioner som behövs för att lösa uppgiften.

Här är det krypterade meddelandet:

        Vr szi wzglim nvw wrmz plmglfkktrugvi. Gv lhh vm nroqlm pilmli, zmmzih oätth zoog fg kå mägvg!

## Länkar

Följande länkar beskriver de variabler och metoder som finns tillgängliga
för strängar i standardbiblioteket:

- https://docs.python.org/3.14/library/string.html#module-string
- https://docs.python.org/3.14/library/stdtypes.html#string-methods

