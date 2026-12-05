import secrets
import string

def frage_ja_nein(frage):
    antwort = input(frage + " (j/n) ")
    return antwort.strip().lower() == "j"

while True:
    try:
        laenge = int(input("Wie lang soll das Passwort sein? "))
        break
    except ValueError:
        print("Das war keine Zahl.")

mindestlaenge = 8
if laenge < mindestlaenge:
    print(f"Die Mindestlänge für ein sicheres Passwort beträgt {mindestlaenge} Zeichen.")
    laenge = mindestlaenge

zeichen = string.ascii_lowercase

if frage_ja_nein("Großbuchstaben?"):
    zeichen += string.ascii_uppercase
if frage_ja_nein("Zahlen?"):
    zeichen += string.digits
if frage_ja_nein("Sonderzeichen?"):
    zeichen += string.punctuation

passwort = ""
for _ in range(laenge):
    passwort += secrets.choice(zeichen)

print("Dein Passwort:", passwort)
