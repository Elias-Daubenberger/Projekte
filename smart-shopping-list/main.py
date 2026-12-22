import getpass

# --- Global variables and configuration ---
shopping_list = []
allowed_options = [1, 2, 3, 4, 5]
file_name = "shopping_list.txt"
mode_number = f"1-{len(allowed_options)}"
units = ["pcs", "kg", "g", "l", "ml"]

# --- Load the shopping list from the file ---
def load():
  shopping_list.clear()
  try:
    with open(file_name, "r", encoding="utf-8") as file:
      for line in file:
        cleaned_line = line.strip()

        # Skip empty lines
        if cleaned_line != "":
          parts = cleaned_line.split(". ", 1)

          # Remove existing item numbering
          if len(parts) == 2 and parts[0].isdigit():
            cleaned_line = parts[1]

          shopping_list.append(cleaned_line)

  # Continue with an empty list if the file does not exist
  except FileNotFoundError:
    pass

# --- Save the shopping list to the file ---
def save():
  with open(file_name, "w", encoding="utf-8") as file:
    # Write each item with its corresponding number
    for number, item in enumerate(shopping_list, start=1):
      file.write(f"{number}. {item}\n")

# --- Confirm Message ---
def confirm(message):
  confirmation = getpass.getpass(message)
  while confirmation.lower() not in ["y", "n"]:
    confirmation = getpass.getpass("Please enter 'y' or 'n': ")
  if confirmation.lower() == "n":
    return False
  return True

# --- Display the main menu ---
def menu():
  while True:
    print(
        "--- SHOPPING LIST ---\n1: Add item\n2: Show list\n3:"
        " Remove item\n4: Clear list\n5: Exit\n--------------------"
    )

    # Read and validate the selected menu option
    try:
      option = int(getpass.getpass(f"What would you like to do? ({mode_number})\n"))
      if option not in allowed_options:
        print(f"Please enter a number between {mode_number}!")
      else:
        return option
    except ValueError:
      print(f"Please enter a valid integer! ({mode_number})")

# --- Add an item to the shopping list ---
def add():
  while True:

    # Continue only if an item name was entered
    while True:
      item = input("Name: ").strip()
      if item.isalpha():
        break
      else:
        print("Please enter an articel name!")

    load()

    # Request the quantity and set the default value
    while True:
      try:
        quantity = int(input("Quantity: "))
        if quantity <= 0:
          raise ValueError
        else:
          break
      except ValueError: print("Please enter a positiv integer!")

    # Display all available units
    print("Available units:")
    for i in range(len(units)):
      print(f"{i+1}. {units[i]}")

    # Read and validate the selected unit
    while True:
      try:
        choice = int(input(f"Unit (1-{len(units)}): "))
        if 1 <= choice <= len(units):
          selected_unit = units[choice - 1]
          break
        elif choice < 1:
          print("Please enter a positive number!")
        elif choice > len(units):
          print(f"No unit found at position {choice}!")
      except ValueError:
        print("Please enter a valid number!")


    # Combine the quantity, unit and item name
    entry = f"{quantity} {selected_unit} {item}"

    # Add the item and save the updated shopping list
    shopping_list.append(entry)
    save()
    print(f"{entry} was added to your shopping list!\n")

    # Ask whether another item should be added
    if not confirm("Do you want to add another item? (y/n)\n"):
      break

# --- Show the shopping list ---
def show():
  load()

  # Check whether the shopping list is empty
  if not shopping_list:
    print("Your list is empty!")
  else:
    # Display all items with their corresponding numbers
    for i in range(len(shopping_list)):
      print(f"{i+1}. {shopping_list[i]}")

  # Wait for the user before returning to the main menu
  input("Press Enter to continue...")

# --- Remove an item from the shopping list ---
def remove():
  while True:
    load()

    # Stop if the shopping list is empty
    if not shopping_list:
      print("Your list is empty!")
      break
    else:
      # Display all items available for removal
      for i in range(len(shopping_list)):
        print(f"{i+1}. {shopping_list[i]}")

    # Validate the entered item index
    while True:
      try:
        item_index = int(getpass.getpass("Which item do you want to remove? (1,2,3,..)\n"))
        if item_index <= 0:
          print("Please enter a positive number!")
        elif item_index > len(shopping_list):
          print(f"No item found at position {item_index}!")
        else:
          break
      except ValueError:
        print("Please enter a valid integer!")

    # Split the selected item into quantity, unit, and name
    quantity_str, unit_str, name = shopping_list[item_index - 1].split(" ", 2)
    current_quantity = int(quantity_str)

    # 2. Ask for the removal quantity safely
    while True:
      try:
        remove_quantity = int(input(f"How many {unit_str} of {name} do you want to remove?\n"))
        if remove_quantity <= 0:
          print("Please enter a positive number!")
        else:
          break
      except ValueError:
        print("Please enter a valid integer!")

    # Calculate the remaining quantity
    new_quantity = current_quantity - remove_quantity

    # Remove the entire item if no quantity remains
    if new_quantity <= 0:
      shopping_list.pop(item_index - 1)
      print(f"{name} was completely removed!")
    else:
      shopping_list[item_index - 1] = f"{new_quantity} {unit_str} {name}"
      print(f"{remove_quantity} {unit_str} {name} removed. New: {new_quantity} {unit_str} {name}")

    # Save the updated shopping list
    save()

    # Ask whether another item should be removed
    if not confirm("Do you want to remove another item? (y/n)\n"):
      break

# --- Clear the entire shopping list ---
def clear():
  load()

  # Request confirmation before clearing the shopping list
  if confirm(f"Are you sure you want to clear the shopping list with {len(shopping_list)} items? (y/n)\n"):
    shopping_list.clear()
    save()
    print("The shopping list has been cleared!")
  else: print("The shopping list was not cleared!")

# --- Main program loop ---
while True:
  load()
  option = menu()

  # Execute the selected menu action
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