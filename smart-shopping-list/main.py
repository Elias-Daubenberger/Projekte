import getpass
#import keyboard()


einkaufsliste = []
erlaubte_optionen = [1, 2, 3, 4, 5]
dateiname = "einkaufsliste.txt"
mode_anzahl = f"1-{len(erlaubte_optionen)}"
einheit = ["Stk", "kg", "g", "l", "ml"]


def laden():
  einkaufsliste.clear()
  try:
    with open(dateiname, "r", encoding="utf-8") as file:
      for zeile in file:
        sauberes_wort = zeile.strip()

        if sauberes_wort != "":
          teile = sauberes_wort.split(". ", 1)

          if len(teile) == 2 and teile[0].isdigit():
            sauberes_wort = teile[1]

          einkaufsliste.append(sauberes_wort)

  except FileNotFoundError:
    pass


def speichern():
  with open(dateiname, "w", encoding="utf-8") as file:
    for nummer, artikel in enumerate(einkaufsliste, start=1):
      file.write(f"{nummer}. {artikel}\n")


def menu():
  while True:
    print(
        "--- EINKAUFSLISTE ---\n1: Artikel hinzufügen\n2: Liste anzeigen\n3:"
        " Artikel löschen\n4: Liste leeren\n5: Programm"
        " Beenden\n--------------------"
    )
    try:
      option = int(getpass.getpass(f"Was möchtest du tun? ({mode_anzahl})\n"))
      if option not in erlaubte_optionen:
        print(f"Bitte gebe eine Zahl zwischen {mode_anzahl} ein!")
      else:
        return option
    except ValueError:
      print(f"Bitte gib eine Ganzzahl ein! ({mode_anzahl})")


def add():
  while True:
    artikel = input("Name: ").strip()

    if artikel != "":
      laden()
      # Menge abfragen
      menge = input("Anzahl: ").strip()
      if menge == "":
        menge = "1"

      # Einheiten dynamisch anzeigen
      print("Verfügbare Einheiten:")
      for i in range(len(einheit)):
        print(f"{i+1}. {einheit[i]}")

      # Einheit auswählen
      while True:
        try:
          wahl = int(input(f"Einheit (1-{len(einheit)}): "))
          if 1 <= wahl <= len(einheit):
            gewaehlte_einheit = einheit[wahl - 1]
            break
          else:
            print(f"Bitte gib eine Zahl zwischen 1 und {len(einheit)} ein!")
        except ValueError:
          print("Bitte gib eine gültige Zahl ein!")


      # Mit Einheit in der Liste speichern
      eintrag = f"{menge} {gewaehlte_einheit} {artikel}"
      einkaufsliste.append(eintrag)
      speichern()
      print(f"{eintrag} wurde zu deiner Einkaufsliste hinzugefügt!\n")

      abfrage_1 = getpass.getpass("Möchtest Du noch einen Artikel hinzufügen? (y/n)")
      if abfrage_1.lower() == "n":
        break


def show():
  laden()
  if not einkaufsliste:
    print("Ihre Liste ist leer!")
  else:
    for i in range(len(einkaufsliste)):
      print(f"{i+1}. {einkaufsliste[i]}")
  input("Drücken Sie Enter zum fortfahren...")


def remove():
  while True:
    laden()
    if not einkaufsliste:
      print("Ihre Liste ist leer!")
      break
    else:
      for i in range(len(einkaufsliste)):
        print(f"{i+1}. {einkaufsliste[i]}")
      delete = int(getpass.getpass("Welchen Artikel möchtest du löschen? (1,2,3,..)\n"))
      # -------------------- Löschen ist konform --------------------
      if delete > 0 and delete <= len(einkaufsliste):
        # 1. Drei Variablen statt zwei:
        menge_str, einheit_str, name = einkaufsliste[delete - 1].split(" ", 2)
        aktuelle_menge = int(menge_str)
        entfernen = int(input(f"Wie viele {einheit_str} von {name} möchtest du entfernen?\n"))

        neue_menge = aktuelle_menge - entfernen
        
        if neue_menge <= 0:
          einkaufsliste.pop(delete - 1)
          print(f"{name} wurde komplett entfernt!")
        else:
          # 2. Einheit beim Zurückspeichern wieder mit einbauen:
          einkaufsliste[delete - 1] = f"{neue_menge} {einheit_str} {name}"
          print(f"{entfernen} {einheit_str} {name} entfernt. Neu: {neue_menge} {einheit_str} {name}")
        speichern()
      # -------------Nicht vorhandener Artikel---------------------
      elif delete > len(einkaufsliste):
        print(f"Die Liste enthält keine Artikel an {delete}. Stelle!")

      # -------------------Negativ oder 0--------------------------
      else:
        print("Du kannst nur positive Zahlen angeben!")

      abfrage_3 = getpass.getpass("Möchtest du noch einen Artikel löschen? (y/n)")
      if abfrage_3.lower() == "n":
        break


def clear():
    laden()
    if getpass.getpass(f"Sind sie sicher, dass Sie die Einkaufsliste mit {len(einkaufsliste)} Produktarten leeren wollen? (y/n)") == "y":
      einkaufsliste.clear()
      speichern()
      print("Die Einkaufsliste wurde geleert!")
    else: print("Die Einkaufsliste wurde nicht geleert!")


while True:
  laden()
  option = menu()
  if option == 1:
    add()
  elif option == 2:
    show()
  elif option == 3:
    remove()
  elif option == 4:
    clear()
  elif option == 5:
    print("Bis zum nächsten Mal!")
    break