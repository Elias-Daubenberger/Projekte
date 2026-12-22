import getpass
#import keyboard()


shopping_list = []
allowed_options = [1, 2, 3, 4, 5]
file_Name = "shopping_list.txt"
mode_number = f"1-{len(allowed_options)}"
unit = ["pcs", "kg", "g", "l", "ml"]


def load():
  shopping_list.clear()
  try:
    with open(file_Name, "r", encoding="utf-8") as file:
      for zeile in file:
        sauberes_wort = zeile.strip()

        if sauberes_wort != "":
          teile = sauberes_wort.split(". ", 1)

          if len(teile) == 2 and teile[0].isdigit():
            sauberes_wort = teile[1]

          shopping_list.append(sauberes_wort)

  except FileNotFoundError:
    pass


def save():
  with open(file_Name, "w", encoding="utf-8") as file:
    for number, article in enumerate(shopping_list, start=1):
      file.write(f"{number}. {article}\n")


def menu():
  while True:
    print(
        "--- shopping_list ---\n1: add article\n2: show list\n3:"
        " delete article\n4: clear list\n5: exit\n--------------------"
    )
    try:
      option = int(getpass.getpass(f"What would you like to do? ({mode_number})\n"))
      if option not in allowed_options:
        print(f"Please enter a number between {mode_number}!")
      else:
        return option
    except ValueError:
      print(f"Please enter a valid integer! ({mode_number})")


def add():
  while True:
    article = input("Name: ").strip()

    if article != "":
      load()
      # Menge abfragen
      menge = input("Anzahl: ").strip()
      if menge == "":
        menge = "1"

      # uniten dynamisch anzeigen
      print("Verfügbare uniten:")
      for i in range(len(unit)):
        print(f"{i+1}. {unit[i]}")

      # unit auswählen
      while True:
        try:
          wahl = int(input(f"unit (1-{len(unit)}): "))
          if 1 <= wahl <= len(unit):
            gewaehlte_unit = unit[wahl - 1]
            break
          else:
            print(f"Bitte gib eine Zahl zwischen 1 und {len(unit)} ein!")
        except ValueError:
          print("Bitte gib eine gültige Zahl ein!")


      # Mit unit in der Liste save
      eintrag = f"{menge} {gewaehlte_unit} {article}"
      shopping_list.append(eintrag)
      save()
      print(f"{eintrag} was added to your shopping list!\n")

      abfrage_1 = getpass.getpass("Do you want to add another article? (y/n)")
      if abfrage_1.lower() == "n":
        break


def show():
  load()
  if not shopping_list:
    print("Your list is empty!")
  else:
    for i in range(len(shopping_list)):
      print(f"{i+1}. {shopping_list[i]}")
  input("Press Enter to continue...")


def remove():
  while True:
    load()
    if not shopping_list:
      print("Your list is empty!")
      break
    else:
      for i in range(len(shopping_list)):
        print(f"{i+1}. {shopping_list[i]}")
      delete = int(getpass.getpass("Which article do you want to delete? (1,2,3,..)\n"))
      # -------------------- Löschen ist konform --------------------
      if delete > 0 and delete <= len(shopping_list):
        # 1. Drei Variablen statt zwei:
        menge_str, unit_str, Name = shopping_list[delete - 1].split(" ", 2)
        aktuelle_menge = int(menge_str)
        entfernen = int(input(f"How many {unit_str} of {Name} do you want to remove?\n"))

        neue_menge = aktuelle_menge - entfernen
        
        if neue_menge <= 0:
          shopping_list.pop(delete - 1)
          print(f"{Name} was completely removed!")
        else:
          # 2. unit beim Zurücksave wieder mit einbauen:
          shopping_list[delete - 1] = f"{neue_menge} {unit_str} {Name}"
          print(f"{entfernen} {unit_str} {Name} removed. New: {neue_menge} {unit_str} {Name}")
        save()
      # -------------Nicht vorhandener article---------------------
      elif delete > len(shopping_list):
        print(f"Die Liste enthält keine article an {delete}. Stelle!")

      # -------------------Negativ oder 0--------------------------
      else:
        print("Du kannst nur positive Zahlen angeben!")

      abfrage_3 = getpass.getpass("Do you want to delete another article? (y/n)")
      if abfrage_3.lower() == "n":
        break


def clear():
    load()
    if getpass.getpass(f"Are you sure you want to clear the shopping list with {len(shopping_list)} items? (y/n)") == "y":
      shopping_list.clear()
      save()
      print("The shopping list has been cleared!")
    else: print("The shopping list was not cleared!")


while True:
  load()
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