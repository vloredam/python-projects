# Triangle OOP – Refactored Version (v2)

## Overview

A refactored object-oriented programming exercise implementing a Triangle class in Python.

This version improves the structure of the program by separating responsibilities between input handling, validation, and the Triangle class itself.

## Features

- Triangle object creation using a class
- Perimeter calculation
- Triangle type classification:
	- Equilateral
	- Isosceles
	- Scalene
- Input validation (numeric and geometric rules)
- Separation of input, validation, and logic

## Technologies

- Python

## Concepts Practiced

- Object-Oriented Programming
- Classes
- Constructors
- Methods
- Functions and modular design
- Input validation
- Error handling (try/except)
- Separation of concerns

## Learning Goals

This version introduces better code organization by separating responsibilities:

- The Triangle class handles geometric calculations
- get_input() handles user input safely
- validate_triangle() ensures valid geometric input
- main() controls program flow

The goal is to demonstrate how refactoring improves readability and maintainability without changing the core functionality.