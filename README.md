# TXON_01 – Command-Line Calculator & Unit Converter

**TXON Python Development Internship – Week 01, Task 01**

An interactive Python command-line utility that performs arithmetic calculations and common unit conversions (temperature, distance, weight).

## Features
- **Calculator:** addition, subtraction, multiplication, division, power, modulus
- **Temperature:** Celsius (C), Fahrenheit (F), Kelvin (K)
- **Distance:** mm, cm, m, km, in, ft, yd, mi
- **Weight:** mg, g, kg, t, oz, lb
- Continuous menu loop with graceful exit (option 5, or Ctrl+C)
- Robust error handling with `try-except`: invalid numbers, division by zero, unknown units, temperatures below absolute zero
- Clean, reusable functions and formatted terminal output

## Requirements
- Python 3.8 or newer
- No external libraries

## How to Run
```bash
git clone https://github.com/<your-username>/TXON_01.git
cd TXON_01
python calculator.py
```

## Example Session
```
============================================
   TXON Calculator & Unit Converter
============================================
  1. Calculator
  2. Temperature Converter
  3. Distance Converter
  4. Weight Converter
  5. Exit
============================================
Select an option (1-5): 2

--- Temperature Conversion ---
  Units: C, F, K
Enter value: 100
Convert from: C
Convert to  : F

  Result: 100 C = 212 F
```

## Project Structure
```
TXON_01/
├── calculator.py
├── requirements.txt
└── README.md
```

## Tech Stack
Python 3 · Functions · Control Flow · Exception Handling
