# CodeAlpha Python Programming Internship Tasks (`codealpha_tasks`)

This repository contains my completed tasks for the **CodeAlpha Python Programming Internship** (December 2026 Batch). All projects are written in pure Python using the standard library — no external packages required.

## Tasks Completed

| Task | Folder | Description | Key Concepts |
|------|--------|-------------|--------------|
| **Task 1: Hangman Game** | [`Task1_Hangman_Game/`](Task1_Hangman_Game/) | Console-based Hangman game with 5 predefined words, ASCII hangman stages, input validation, and 6 incorrect guess limit. | `random`, `while` loop, `if-else`, strings, lists |
| **Task 2: Stock Portfolio Tracker** | [`Task2_Stock_Portfolio_Tracker/`](Task2_Stock_Portfolio_Tracker/) | Calculates total stock investment using hardcoded prices and optionally exports the portfolio summary to `.txt` or `.csv`. | Dictionaries, arithmetic, I/O, `csv` file handling |
| **Task 3: Task Automation (Email Extractor)** | [`Task3_Task_Automation/`](Task3_Task_Automation/) | Automates extracting unique email addresses from a `.txt` file using regex and saving them to an output file. | `re`, `os`, `sys`, file handling |
| **Task 4: Basic Chatbot** | [`Task4_Basic_Chatbot/`](Task4_Basic_Chatbot/) | Simple rule-based CLI chatbot responding to greetings, status checks, date/time queries, jokes, help, and exit commands. | Functions, `if-elif`, loops, `datetime`, I/O |

## How to Run

Make sure Python 3 is installed, then run any task from the repository root:

```bash
# Task 1: Hangman Game
python Task1_Hangman_Game/hangman.py

# Task 2: Stock Portfolio Tracker
python Task2_Stock_Portfolio_Tracker/stock_tracker.py

# Task 3: Email Extractor Automation
python Task3_Task_Automation/email_extractor.py
# Or pass custom file paths:
# python Task3_Task_Automation/email_extractor.py input.txt output.txt

# Task 4: Basic Chatbot
python Task4_Basic_Chatbot/chatbot.py
```

## Notes
- Task 3 includes a sample input file (`sample_text.txt`) so you can test the script immediately by pressing Enter at the prompts.
- Task 2 supports saving your portfolio summary as `portfolio_summary.txt` or `portfolio_summary.csv`.
