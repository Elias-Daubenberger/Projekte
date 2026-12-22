import getpass
# import keyboard()

shopping_list = []
allowed_options = [1, 2, 3, 4, 5]
file_name = "shopping_list.txt"
mode_number = f"1-{len(allowed_options)}"
units = ["pcs", "kg", "g", "l", "ml"]


def load():
  shopping_list.clear()
  try:
    with open(file_name, "r", encoding="utf-8") as file:
      for line in file:
        cleaned_line = line.strip()

        if cleaned_line != "":
          parts = cleaned_line.split(". ", 1)

          if len(parts) == 2 and parts[0].isdigit():
            cleaned_line = parts[1]

          shopping_list.append(cleaned_line)

  except FileNotFoundError:
    pass


def save():
  with open(file_name, "w", encoding="utf-8") as file:
    for number, item in enumerate(shopping_list, start=1):
      file.write(f"{number}. {item}\n")


def menu():
  while True:
    print(
        "--- SHOPPING LIST ---\n1: Add item\n2: Show list\n3:"
        " Remove item\n4: Clear list\n5: Exit\n--------------------"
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
    item = input("Name: ").strip()

    if item != "":
      load()

      # Ask for the quantity
      quantity = input("Quantity: ").strip()
      if quantity == "":
        quantity = "1"

      # Display available units dynamically
      print("Available units:")
      for i in range(len(units)):
        print(f"{i+1}. {units[i]}")

      # Select a unit
      while True:
        try:
          choice = int(input(f"Unit (1-{len(units)}): "))
          if 1 <= choice <= len(units):
            selected_unit = units[choice - 1]
            break
          else:
            print(f"Please enter a number between 1 and {len(units)}!")
        except ValueError:
          print("Please enter a valid number!")


      # Save the item with its quantity and unit
      entry = f"{quantity} {selected_unit} {item}"
      shopping_list.append(entry)
      save()
      print(f"{entry} was added to your shopping list!\n")

      confirmation = getpass.getpass("Do you want to add another item? (y/n)")
      if confirmation.lower() == "n":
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
      item_index = int(getpass.getpass("Which item do you want to remove? (1,2,3,..)\n"))

      # -------------------- Valid item selection --------------------
      if item_index > 0 and item_index <= len(shopping_list):

        # Extract quantity, unit and item name
        quantity_str, unit_str, name = shopping_list[item_index - 1].split(" ", 2)
        current_quantity = int(quantity_str)
        remove_quantity = int(input(f"How many {unit_str} of {name} do you want to remove?\n"))

        new_quantity = current_quantity - remove_quantity

        if new_quantity <= 0:
          shopping_list.pop(item_index - 1)
          print(f"{name} was completely removed!")
        else:

          # Update the item while preserving its unit
          shopping_list[item_index - 1] = f"{new_quantity} {unit_str} {name}"
          print(f"{remove_quantity} {unit_str} {name} removed. New: {new_quantity} {unit_str} {name}")
        save()

      # -------------------- Item does not exist --------------------
      elif item_index > len(shopping_list):
        print(f"No item found at position {item_index}!")

      # -------------------- Negative number or zero --------------------
      else:
        print("Please enter a positive number!")

      confirmation = getpass.getpass("Do you want to remove another item? (y/n)")
      if confirmation.lower() == "n":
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
    print("See you next time!")
    break