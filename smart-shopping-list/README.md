# SmartShoppingList

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Cross--Platform-555555?style=for-the-badge)
![Interface](https://img.shields.io/badge/Interface-CLI-0078D4?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-In%20Development-orange?style=for-the-badge)
![Dependencies](https://img.shields.io/badge/Dependencies-None-success?style=for-the-badge)

A lightweight, terminal-based shopping list application written in Python, designed to make everyday shopping organization simple and efficient.

SmartShoppingList is an actively developed personal software project focused on learning Python, improving software architecture, and applying professional development practices.

---

## Features

- Add items with individual quantities and measurement units.
- Display a numbered shopping list.
- Remove individual items or reduce their quantities.
- Automatically remove items when no quantity remains.
- Clear the entire shopping list with user confirmation.
- Automatically save and load shopping data.
- Persistent local storage using a text file.
- Dynamic menu and unit selection.
- No external Python dependencies.

## Supported Units

| Unit | Description |
| --- | --- |
| `pcs` | Pieces |
| `kg` | Kilograms |
| `g` | Grams |
| `l` | Liters |
| `ml` | Milliliters |

## Preview

```text
--- SHOPPING LIST ---
1: Add item
2: Show list
3: Remove item
4: Clear list
5: Exit
--------------------
```

Example shopping list:

```text
1. 2 kg Apples
2. 1 l Milk
3. 6 pcs Eggs
4. 500 g Pasta
5. 250 ml Cream
```

## Getting Started

### Requirements

- Python 3.6 or newer
- A terminal or command prompt
- Git (optional, for cloning the repository)

No additional packages or external libraries are required.

### Installation

Clone the repository:

```bash
git clone https://github.com/Elias-Daubenberger/Projekte.git
```

Navigate to the project directory:

```bash
cd Projekte/smart-shopping-list
```

### Running the Application

Start the application:

```bash
python main.py
```

Depending on your operating system and Python installation, you may need to use:

```bash
python3 main.py
```

## Usage

| Option | Action | Description |
| --- | --- | --- |
| 1 | Add item | Add a new item with a quantity and unit. |
| 2 | Show list | Display all saved shopping items. |
| 3 | Remove item | Reduce an item's quantity or remove it completely. |
| 4 | Clear list | Delete all items after confirmation. |
| 5 | Exit | Close the application. |

## Project Structure

```text
smart-shopping-list/
├── main.py
├── README.md
├── CHANGELOG.md
├── .gitignore
└── shopping_list.txt
```

| File | Purpose |
| --- | --- |
| `main.py` | Main application and program logic |
| `README.md` | Project documentation |
| `CHANGELOG.md` | Version history and documented changes |
| `.gitignore` | Git exclusion rules |
| `shopping_list.txt` | Automatically generated local shopping data |

## Data Storage

Shopping data is stored locally in `shopping_list.txt`.

Each item contains a quantity, measurement unit, and item name. Items are numbered when written to the file, and their numbering is removed when loaded into memory.

The application automatically creates the file when shopping data is first saved.

Local shopping data is excluded from version control to prevent personal data from being uploaded to GitHub.

## Application Architecture

The application is organized into individual functions, each responsible for a specific operation.

| Function | Responsibility |
| --- | --- |
| `load()` | Load existing shopping data |
| `save()` | Save shopping data to the local file |
| `menu()` | Display and handle menu options |
| `add()` | Add new shopping items |
| `show()` | Display the shopping list |
| `remove()` | Remove items or reduce quantities |
| `clear()` | Clear all shopping items |

## Technologies

| Technology | Purpose |
| --- | --- |
| Python | Core programming language |
| Python Standard Library | File handling and user interaction |
| Git | Version control |
| GitHub | Source code hosting and project management |
| GitHub CLI | Repository management |

## Development Roadmap

The project is being developed incrementally, with each version introducing improvements, new functionality, or architectural changes.

| Version | Planned Milestone | Status |
| --- | --- | --- |
| v0.1.0 | Initial command-line application | Completed |
| v0.1.1 | Stability improvements and input validation | In Progress |
| v0.2.0 | Structured data and JSON storage | Planned |
| v0.3.0 | Item categories and price management | Planned |
| v0.4.0 | Search, filtering and sorting | Planned |
| v0.5.0 | Object-oriented architecture | Planned |
| v0.6.0 | SQLite database integration | Planned |
| v0.7.0 | Automated testing and continuous integration | Planned |
| v0.8.0 | Graphical user interface | Planned |
| v0.9.0 | User experience and performance improvements | Planned |
| v1.0.0 | First stable release | Planned |

The roadmap is subject to change as the project evolves.

## Known Limitations

SmartShoppingList is currently an early development project.

- Quantities are intended to be positive integers.
- Input validation is not yet complete.
- Invalid input may cause unexpected application behavior.
- Data is currently stored in a plain text file.
- The application does not yet include a graphical user interface.
- Automated tests are not yet implemented.

These limitations are planned to be addressed in future releases.

## Development Goals

This project serves as a practical environment for developing software engineering skills, including:

- Python programming
- Clean code principles
- Software architecture
- Error handling and debugging
- Data structures
- Object-oriented programming
- Database integration
- Automated testing
- Version control and release management
- User interface development

## Versioning

This project follows [Semantic Versioning](https://semver.org/).

```text
MAJOR.MINOR.PATCH
```

- **MAJOR:** Incompatible changes or major releases.
- **MINOR:** New backward-compatible features.
- **PATCH:** Bug fixes and minor improvements.

For detailed changes, see the [CHANGELOG](CHANGELOG.md).

## Contributing

This is primarily a personal learning and development project.

Feedback, suggestions, and bug reports are welcome through GitHub Issues.

## Author

**Elias Daubenberger**

Aspiring software developer with an interest in Python, application development, and modern software engineering.

[![GitHub](https://img.shields.io/badge/GitHub-Elias--Daubenberger-181717?style=for-the-badge&logo=github)](https://github.com/Elias-Daubenberger)

---

**SmartShoppingList — A small project with continuous development.**
