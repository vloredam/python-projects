# Triangle OOP – Initial Version (v1)

## Overview

This project is a basic object-oriented programming exercise in Python that models a triangle and performs simple geometric calculations.

This is the initial version of the project, where most of the logic is encapsulated inside the Triangle class.

## Features

- Triangle object creation using a class
- Triangle validity check using geometric rules
- Perimeter calculation
- Triangle type classification:
	- Equilateral
	- Isosceles
	- Scalene

## Project Structure

In this version, most responsibilities are handled directly by the Triangle class:

	- is_valid() → checks if three sides form a valid triangle
	- perimeter() → calculates the perimeter
	- triangle_type() → determines the type of triangle
	- main() → handles user input and program execution

Characteristics of This Version
	- Validation logic is encapsulated inside the class
	- Input handling is mixed with execution flow
	- Simpler structure, but less separation of concerns
	- Direct coupling between data, validation, and behavior

This version represents a more traditional and straightforward OOP approach.

## Technologies
- Python
- Regular Expressions (`re`)

## Concepts Practiced
Object-Oriented Programming (OOP)
Classes and constructors
Methods and encapsulation
Basic conditional logic
User input handling

## How to Run
```bash
python triangle_oop_v1.py
```

## Learning Goals

This version focuses on understanding the basics of OOP in Python:
How to model real-world objects using classes
How to implement methods inside a class
How to encapsulate behavior and data together

It serves as the foundation for later refactoring into a more modular design.