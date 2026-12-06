# Golf Club Membership

This is a Python program for golf club staff. It allows them to register amateur and professional members, calculate their annual fees and search for saved registrations
by name. It saves the details to a CSV file so that it can be accessed again when the program is next opened.

## How to run it
You'll need Python 3. You should keep the files in the same folder. The program uses modules that come with Python, so there are no extra packages to install.

1. On GitHub, click Code, then  Download ZIP and extract the ZIP file
2. Open a terminal in the folder that contains `main.py`
3. Run `python main.py`
The Golf Club Membership menu will appear in the terminal.

## What the program does
- Register an amateur member and calculate their fee using their handicap.
- Register a professional member and calculate their fee based on whether they play internationally.
- View saved members and their annual fees
- Search for a member by name, regardless of capitalization

## Example
Choose 4 to register a professional member. Enter "Pablo" as the name, "67" as the age, "m" as the gender code, and "no" when asked if Pablo plays internationally.
The program will show an annual fee of 2100.00.

## Project files
main.py: Runs the menu and asks for input
members.py: Defines the member classes and calculates their fees
registration_store.py: saves, loads, and searches registrations
registrations.csv: Stores the registrations. The program creates it when a member is first saved if the file doesn't already exist.
