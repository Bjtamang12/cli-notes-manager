import os

def add():
    # Prompt user for note title and content
    title = input('Enter the title of note:\n')
    content = input('Write notes content:\n')

    # Create a .txt file with the given title and write content to it
    with open(f'{title}.txt', 'w') as f:
        f.write(content)

    print('Note created!!\n')

def view():
    # Empty list to store .txt files
    files = []

    # Collect all .txt files in current directory
    for file in os.listdir():
        if file.endswith('.txt'):
            files.append(file)

    # Display numbered list of files
    for i, file in enumerate(files, start=1):
        print(f'{i}. {file}')

    # Prompt user to pick a file by number
    notes_choice = int(input('What do you want to view?\n'))

    # Convert 1-based input to 0-based index
    file_name = files[notes_choice - 1]

    # Open and print the file content
    with open(file_name, 'r') as f:
        print(f.read())

def delete():
    # Empty list to store .txt files
    files = []

    # Collect all .txt files in current directory
    for file in os.listdir():
        if file.endswith('.txt'):
            files.append(file)

    # Display numbered list of files
    for i, file in enumerate(files, start=1):
        print(f'{i}.{file}')

    # Prompt user to pick a file by number
    num = int(input('Which note do you want to delete?\n'))

    # Ask user to confirm before deleting
    confirm = input(f'Are you sure you want to delete {files[num - 1]}? (yes/no)\n')

    if confirm.lower() == 'yes':
        # Delete the selected file
        os.remove(files[num - 1])
        print('Note deleted!\n')
    else:
        print('Cancelled!\n')

def edit():
    # Empty list to store .txt files
    files = []

    # Collect all .txt files in current directory
    for file in os.listdir():
        if file.endswith('.txt'):
            files.append(file)

    # Display numbered list of files
    for i, file in enumerate(files, start=1):
        print(f'{i}.{file}')

    # Prompt user to pick a file by number
    notes_choice = int(input('What file do you want to edit?\n'))

    # Convert 1-based input to 0-based index
    file_name = files[notes_choice - 1]

    # Show current content before editing
    with open(file_name, 'r') as f:
        print(f.read())

    # Prompt user for new content
    notes_edit = input('Edit notes:\n')

    # Overwrite the file with new content
    with open(file_name, 'w') as f:
        f.write(notes_edit)

def search():
    # Empty list to store .txt files
    files = []

    # Collect all .txt files in current directory
    for file in os.listdir():
        if file.endswith('.txt'):
            files.append(file)

    # Prompt user for search query
    search = input('Search notes:\n')

    # List to store tuples of (filename, match_type)
    results = []

    for file in files:
        # First check if query matches the filename
        if search.lower() in file.lower():
            results.append((file, 'Name match'))
        else:
            # If filename doesn't match, check inside file content
            with open(file, 'r') as f:
                content = f.read()
                if search.lower() in content.lower():
                    results.append((file, 'Content match'))

    # If no results found, notify user and exit function
    if len(results) == 0:
        print('Note not found\n')
        return

    # Display numbered list of matching files with match type
    for i, (file, match_type) in enumerate(results, start=1):
        print(f'{i}.{file} ({match_type})')

    # Ask if user wants to open one of the results
    choice = input('Do you want to open one? (Yes/No)\n')

    if choice.lower() == 'yes':
        # Prompt user to pick which result to open
        note_choice = int(input('Which one?\n'))

        # Get the tuple and extract filename using [0]
        file_name = results[note_choice - 1]
        with open(file_name[0], 'r') as f:
            print(f.read())

        # Pause so user can read before returning to main menu
        input('\nPress enter to continue..\n')


# Keep looping until user chooses to exit
while True:
    try:
        choice = int(input('What do you want to do?\n 1.Create note\n 2.View notes\n 3.Delete note\n 4.Edit note\n 5.Search notes\n 6.Exit\n'))
    except ValueError:
        print('Please enter a number!\n')
        continue

    # Route to correct function based on user choice
    match choice:
        case 1:
            add()
        case 2:
            view()
        case 3:
            delete()
        case 4:
            edit()
        case 5:
            search()
        case 6:
            print('Thanks for using!!')
            break
        case _:
            print('Please choose between 1-6!\n')
