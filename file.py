# Program that reads a file and writes a modified version to a new file.
# Asks the user for a filename and handle errors if it doesn’t exist or can’t be read.

file_name = input("Enter file name: ")  # Asking user for filename

try:
    # Trying to open the file in read mode
    with open(file_name, 'r') as f:
        contents = f.read() 

except FileNotFoundError:
    # Handle if the file does not exist
    print("Error: File doesn't exist")

except PermissionError:
    # Handles if the file cannot be read (no permission)
    print("Error: You don't have permission to read this file")

else:
    # If no error, writes contents to a new file
    with open('output.txt', 'w') as f_out:
        f_out.write(contents)

    print("Success! File copied and saved to output.txt")
