import os
import shutil

file_list = os.listdir('.') # Get the list of all files in the directory
file_list.remove('organiser.py') # Do not include the script in the process
extensions = []

try:
    for file in file_list:
        if os.path.isfile(file): #Check if it'a file
            name, ext = os.path.splitext(file) # Get filename and extensiom
            if ext: # Check if it is a visible normal file
                if not ext in extensions: # Check if the appropriate folder exists
                    extensions.append(ext) # Mark as having a dedicated forder
                    os.mkdir(ext[1:]) # Create a folder based on extension name name
                if os.path.isdirectory(ext[1:]): # Only move jf directory successfuly created
                    shutil.move(file, f"{ext[1:]}/") # Move the file into the folder with i5s extension name
except Exception as e:
    print("Something went wrong ", e)
finally:
    print("Program finished")