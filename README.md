# Mall Management System

A Python OOP-based command-line application for managing mall entities such as stores, restaurants, cinemas, parking spaces, food courts, and booths.

## Features

- Add, display, search, update, delete, and sort mall entities
- Supports 6 entity types, all inheriting from a common `MallEntity` base class
- Simple interactive menu-driven interface

## Entity Types

| Type | Extra Attribute |
|------|----------------|
| Store | Store Type |
| Restaurant | Cuisine |
| Cinema | Number of Rooms |
| Parking Space | Location |
| Food Court | Theme |
| Booth | Booth Type |

## Class Structure

```
MallEntity (base class)
├── Store
├── Restaurant
├── Cinema
├── ParkingSpace
├── FoodCourt
└── Booth
```

## How to Run

Make sure you have Python 3 installed, then run:

```bash
python mall_management.py
```

## Usage

On launch, you'll see a menu:

```
Menu:
1. Add Record
2. Display All Records
3. Search Record by ID
4. Update Record
5. Delete Record
6. Sort Records
7. Exit
```

Follow the prompts to manage your mall entities.

## Requirements

- Python 3.x
- No external libraries required

## OOP Concepts Used

- **Inheritance** — all entity classes extend `MallEntity`
- **Polymorphism** — each class overrides `display_details()`
- **Encapsulation** — entity attributes are managed through class instances
