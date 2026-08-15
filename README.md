# Python File Assistant — Project 01

A beginner Python command-line application for reading and rewriting text files.

## Project Description

This is my first Python project.

The program is a simple command-line file assistant. It greets the user, presents two available features, and allows the user to either **read/open** a text file or **rewrite** one.

The available files are:

* `test.txt`
* `warmup.txt`
* `ex15_sample.txt`

This organizes the main program inside an `Intro()` function and uses conditional statements to handle the user's selected feature.

## Features

### 1. Read/Open Files

The user can select **Read/open files.** and choose one of the available text files.

The program opens the selected file and displays its contents.

### 2. Rewrite Files

The user can select **rewrite files.** and choose a file to rewrite.

The program:

1. Opens the selected file in write mode.
2. Erases its existing contents.
3. Requests three new lines from the user.
4. Writes the new lines to the file.
5. Closes the file.

> **Warning:** Rewriting a file removes its existing contents. Do not use this feature on important files without a backup.

### 3. Command Error Handling

If the user enters a command that does not match the available features, the program displays:

```text
COMMAND ERROR
```

If the user enters a filename that is not available, the program reports that the file does not exist.

## Requirements

* Python 3.x
* The following text files should be in the same directory as `Project01.py`:

```text
test.txt
warmup.txt
ex15_sample.txt
```

No external Python packages are required.

## How to Run

Open a terminal in the project directory and run:

```bash
python Project01.py YourName
```

For example:

```bash
python Project01.py John
```

The program will greet you and ask which feature you want to use.

## Example

```text
Hi John, I'm Project01.py your Assistant.
Here are the features i have below:
(1) Read/open files.
(2) rewrite files.
What feature would you like to use? Sir
>>> Read/open files.
```

You can then select one of the available text files.

## Concepts Practiced

This project demonstrates:

* Importing from the `sys` module
* Command-line arguments with `argv`
* Functions
* Variables
* Strings
* f-strings
* `input()`
* `if`, `elif`, and `else`
* File opening with `open()`
* Reading files with `.read()`
* Writing files with `.write()`
* Truncating files with `.truncate()`
* Closing files with `.close()`
* User interaction through the command line
* Basic error handling with conditional statements

## Project Structure

```text
Python-file-assistant/
├── Project01.py
├── test.txt
├── warmup.txt
├── ex15_sample.txt
├── README.md
├── .gitignore
└── LICENSE
```

## Project Status

**Project 01 — Updated Version**

This project is part of my Python learning journey and focuses on strengthening fundamental Python programming and file-handling skills.

## Author

**Ahmad Nasir**
