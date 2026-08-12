# File Assistant — Project 01

A beginner Python command-line project for practicing basic file handling, user input, and conditional statements.

## Project Description

This project is an interactive command-line file assistant written in Python.

The program allows the user to:

* Enter their name and receive a personalized greeting.
* View the available text files.
* Select a text file to open and read.
* Select a text file to rewrite.
* Enter three new lines of text to write into the selected file.

The project currently works with:

* `test.txt`
* `warmup.txt`
* `ex15_sample.txt`

## Setup

### Requirements

* Python 3.x
* The three `.txt` files should be located in the same directory as `Project01.py`.

No external Python packages are required.

### Project Structure

```text
Project01/
├── Project01.py
├── test.txt
├── warmup.txt
├── ex15_sample.txt
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
└── GITHUB_UPLOAD_CHECKLIST.md
```

## Usage

Run the program from your terminal:

```bash
python Project01.py YourName
```

For example:

```bash
python Project01.py Ahmad
```

The program will then guide you through the available options.

### Reading a File

The program displays the available `.txt` files and asks which one you want to open.

For example:

```text
Which file would you like to open?, sir
>>> test.txt
```

The contents of the selected file are then displayed.

### Rewriting a File

The program can also rewrite one of the available files.

It asks for three lines of new text and writes them into the selected file.

> **Warning:** The rewrite feature opens the file using write mode (`"w"`), which removes the existing contents before writing the new text. Do not use it on important files without making a backup.

## Features

* Command-line arguments
* Personalized user greeting
* Interactive user input
* Text file reading
* Text file writing
* File truncation
* File selection
* Conditional logic
* Basic command-line interface

## Concepts Learned

This project practices the following Python concepts:

* `sys.argv`
* Variables
* Strings
* f-strings
* `input()`
* `if`, `elif`, and `else`
* `open()`
* Reading files with `.read()`
* Writing files with `.write()`
* File truncation with `.truncate()`
* Closing files with `.close()`
* Basic command-line interaction

## Project Status

This is Project 01 in my Python learning journey.

The purpose of the project is to practice Python fundamentals and basic file handling through a simple command-line application.

## Author

Ahmad Nasir
