# Structure-Creator
📁 Interactive Project Structure Creator (CLI)

An interactive CLI-based Python script that allows you to manually define any project structure and instantly generate it on your local machine.

Instead of hardcoding templates, you simply type the folder and file paths line by line — the script automatically creates all required directories and files.

✨ Features

Interactive input directly from the command line

Supports any custom project structure

Automatically distinguishes between folders and files

Creates nested directories safely

Skips existing files and folders without errors

Lightweight, dependency-free Python script

🧠 How It Works

You enter paths one per line:

Paths ending with / are treated as directories

Other paths are treated as files

Empty line finishes the input and starts generation

Example input:

project/
project/bot.py
project/mafiles/
project/mafiles/account.maFile
project/index.json

▶ Usage
python structure_creator.py


Then type your project structure line by line and press Enter on an empty line to generate it.
