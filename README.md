# Random Number Generator

A simple Python desktop application built with Tkinter.

## Features

- Generates random integers between 0 and 100 (inclusive).
- Automatically generates a new number every 5 seconds.
- Allows manual number generation using a button.
- Simple graphical interface.

## Requirements

- Windows
- Python installed with Tkinter (included in most standard Python installations).

## Running the application without a CMD window

You can launch the application without opening a command prompt by using Python's `pythonw.exe`.

### 1. Locate pythonw.exe

Find your Python installation directory and locate `pythonw.exe`. It is usually in the same folder as `python.exe`.

### 2. Create a desktop shortcut

1. Right-click on your desktop.
2. Select **New → Shortcut**.
3. Enter the following as the shortcut location:

   `"C:\Path\To\Python\pythonw.exe" "C:\Path\To\random_generator.py"`

4. Replace the paths with the actual locations of your Python installation and project file.
5. Click **Next** and name the shortcut `Random Number Generator`.
6. Click **Finish**.

You can now launch the application by double-clicking the desktop shortcut, without opening a CMD window.

**Note:** Python must be installed on the computer to run the application this way.

## Running from the terminal

Alternatively, run the application normally:

```bash
python random_generator.py
```

## License

Personal project. Feel free to modify and use it.

