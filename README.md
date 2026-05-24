

## Project Description
The **Temperature Conversion Program** is a command-line Python application designed to effortlessly convert temperatures between three standard units: Celsius, Fahrenheit, and Kelvin. It features a clean, professional user interface, robust error handling for unexpected inputs, and a continuous loop that allows users to perform multiple conversions in a single session. This project is ideal for beginners looking to understand foundational Python concepts, or as a handy utility tool.

---

## Features
- **Multi-Unit Conversion:** Convert seamlessly between Celsius (C), Fahrenheit (F), and Kelvin (K).
- **Input Validation:** Prevents program crashes by ensuring only valid numbers and characters are accepted.
- **Error Handling:** Gracefully handles edge cases, such as preventing negative Kelvin values (absolute zero).
- **Multiple Conversions Support:** Includes a continuous loop, allowing the user to convert as many times as they want without restarting the app.
- **Professional Terminal Interface:** Clean and easy-to-read formatting for a great user experience.

---

## Technologies Used
- **Python 3**: Core programming language used for all logic and execution.

---

## Folder Structure
```text
PRODIGY_SD_01/
│
├── main.py       # The core Python script containing all the logic
└── README.md     # Documentation explaining the project and how to run it
```

---

## Beginner-Friendly Code Explanation
The `main.py` file is structured using **Functions** to keep the code clean, modular, and organized. Here is a breakdown of what each part does:

- **`print_welcome_message()`**: Prints the starting banner when the program is run.
- **`get_temperature()`**: Uses a `while` loop and `try...except` block to ask the user for a number. If a letter is typed instead of a number, the program catches the mistake and asks again.
- **`get_unit()`**: Asks the user for the unit (C, F, or K). It uses `.upper()` to make sure input like 'c' is treated as 'C'.
- **Conversion Functions (`convert_celsius`, `convert_fahrenheit`, `convert_kelvin`)**: These take the temperature value, apply mathematical formulas, and return the converted values for the other two units.
- **`display_results()`**: Takes the converted values and prints them out nicely, formatting the numbers to 2 decimal places using `:.2f`.
- **`main()`**: The conductor of the program. It calls the other functions in order, and manages the main loop that asks the user if they want to perform another conversion.

---

## How to Run
1. Open your terminal or command prompt (In VS Code: `Ctrl` + `\`` or `Cmd` + `J` on Mac).
2. Ensure you are in the `PRODIGY_SD_01` folder.
3. Run the following command:
   ```bash
   python3 main.py
   ```

---

## Example Output
```text
===== Temperature Converter =====

Enter temperature: 25
Enter unit (C/F/K): C

Converted Temperatures:
Fahrenheit: 77.00 °F
Kelvin: 298.15 K

Do you want another conversion? (yes/no): no

Thank you for using the Temperature Converter. Goodbye!
```

---



## Future Improvements
Once you are comfortable with this code, here are a few ways the project could be expanded:
- **Graphical User Interface (GUI):** Use Python libraries like `tkinter` or `PyQt` to create windows, buttons, and text boxes.
- **Web App Version:** Use a lightweight framework like `Flask` or `FastAPI` to turn this into a web application.
- **Conversion History:** Save every conversion the user does into a list, and print a "Session History" table upon exiting.
- **File Export:** Write the conversion history to a `.txt` or `.csv` file.

---

## Author
**Sanskruti Asati**
