# Personal Finance Simulator

A simple personal finance manager built with Python and Tkinter. This project lets you record income and expenses, view transaction history, and analyze spending by category using a graphical interface.

## Features

- Register income and expenses
- Select expense categories from a dropdown menu:
  
    - Transportation
    - Housing
    - Services
    - Leisure
    - Health
    - Education
    - Savings
    - Personal
    - Other
    
- View a transaction history table
- See a financial summary with total income, total expenses, and balance
- Display spending grouped by category
- Show category percentages for expenses
- Edit and delete existing transactions from the table
- Persist data in `finanzas.json`

## Project Structure

- `app.py` - Entry point that starts the Tkinter GUI
- `gui_main.py` - Main graphical interface and program logic
- `gui_dialogs.py` - Dialog windows for adding/editing income and expense entries
- `gui_reports.py` - Helper functions to render reports and summaries in the GUI
- `operations.py` - Core operations and category definitions
- `storage.py` - JSON persistence for transactions
- `models.py` - `Movimiento` model definition
- `reports.py` - CLI-based reporting functions (legacy or alternate use)
- `finanzas.json` - Stored finance records data

## Requirements

- Python 3.x
- `tkinter` (usually included with Python on Windows)

## How to Run

1. Open a terminal in the project folder.
2. Run:

```bash
python app.py
```

3. Use the buttons in the GUI to add income or expenses, edit/delete entries, and review reports.

## Notes

- The app saves all movements to `finanzas.json` automatically.
- If `finanzas.json` does not exist, the app creates it when the first transaction is added.
- The GUI is designed for easy data entry and quick analysis.

## License

This is a small personal project. Feel free to adapt it for your own use.
