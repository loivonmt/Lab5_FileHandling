# Step 1: Import Path from pathlib
from pathlib import Path

student_id = "2025-0298"
student_name = "LOIS YVONNE M. TRINIDAD"

# Step 2: Define a custom folder in your Documents directory
output_dir = Path.home() / "Documents" / "PythonFiles"
output_dir.mkdir(exist_ok=True) # Creates folder if missing
# Step 3: Define the file path
file_path = output_dir / "Act5_example.txt"
# Step 4: Write text to the file
with open(file_path, "w", encoding="utf-8") as file:
 file.write("Hello, Welcome to Python Programming!\n")
 file.write("File saved safely with pathlib.\n")
 file.write("Python makes file handling easy!")

# Step 5: Confirm that the file is saved
print(f"File saved to: {file_path.resolve()}")

# --- Step 1: Read the entire file content if it exists ---
print("\nReading full content:")
if file_path.exists():
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
        print(content)

# --- Step 2: Read line-by-line with "Try It" challenges ---
print("\nProcessing lines:")
with open(file_path, "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, 1):
        # Challenge 1: Only print lines containing "Python"
        if "Python" in line:
            # Challenge 2: Count words using .split()
            words = line.split()
            word_count = len(words)
            
            print(f"Line {line_number}: {line.strip()} | Words: {word_count}")

# --- Step 3: Appending Data ---

# Challenge 1: Append multiple lines using a list and writelines()
additional_lines = [
    "\nThis line was added using append mode!",
    "\nAdding more content with writelines().",
    "\nThis is another appended line."
]

with open(file_path, "a", encoding="utf-8") as file:
    file.writelines(additional_lines)

# Challenge 2: Ask the user for input and append it
user_text = input("\nEnter something to add to the file: ")

with open(file_path, "a", encoding="utf-8") as file:
    # Adding a \n so the user's input starts on its own line
    file.write(f"\nUser added: {user_text}")

print("Data appended successfully.")

# Final Step: Print the final result to see everything combined
print("\n--- Final Updated File Content ---")
if file_path.exists():
    with open(file_path, "r", encoding="utf-8") as file:
        print(file.read())

from datetime import datetime
import shutil

# Step 2: Ensure backup directory exists (using your existing output_dir)
backup_dir = output_dir 

# Step 3: Define a function to write a file with backup
def write_with_backup(filename: str, content: str):
    file_path = backup_dir / filename
    
    # Create backup if file exists
    if file_path.exists():
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        # Challenge 1: Adding Surname to backup (Example: "TRINIDAD")
        backup_name = f"{file_path.stem}_TRINIDAD_backup_{timestamp}{file_path.suffix}"
        backup_path = file_path.with_name(backup_name)
        
        shutil.copy2(file_path, backup_path)
        print(f"Backup saved: {backup_path.name}")

    # Write the new content
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)
    print(f"File saved: {file_path.name}")

# Challenge 2: Function to list only backups for a specific filename
def list_backups_for(target_filename: str):
    print(f"\nListing backups for {target_filename}:")
    stem = Path(target_filename).stem
    for backup in backup_dir.glob(f"{stem}*backup*"):
        print(f"- {backup.name}")

# Step 5: Run demonstration
print("\n=== Safe File Operations Demo ===")
print("\n1. Creating new file:")
write_with_backup("demo.txt", "Initial content")

print("\n2. Updating file (with backup):")
# Run this twice to see multiple backups!
write_with_backup("demo.txt", "Updated content at " + datetime.now().strftime("%H:%M:%S"))

# Show the specific backups
list_backups_for("demo.txt")

# --- Quick way to see the file content in the terminal ---
print("\n--- Current Content of demo.txt ---")
demo_path = backup_dir / "demo.txt"
if demo_path.exists():
    print(demo_path.read_text(encoding="utf-8"))
else:
    print("File not found!")

from pathlib import Path
from datetime import datetime
import shutil

# Step 1 & 2: Change working directory to Surname_Activity_5
# Replace 'TRINIDAD' with your actual surname if needed
base_dir = Path.home() / "Documents" / "TRINIDAD_Activity_5"
base_dir.mkdir(parents=True, exist_ok=True)

def file_manager():
    print(f"Working Directory: {base_dir}")
    file_name = input("Enter filename (e.g., notes.txt, data.csv, or readme.md): ")
    file_path = base_dir / file_name

    while True:
        print("\n--- MENU ---")
        print("1. Write to file (Overwrite)")
        print("2. Append to file")
        print("3. Read file")
        print("4. Backup file")
        print("5. List all backups") # New Option
        print("6. Exit")
        
        choice = input("Choose an option (1-6): ")

        if choice == "1":
            content = input("Enter content to write:\n")
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)
            print("File written successfully.")

        elif choice == "2":
            more = input("Enter content to append:\n")
            with open(file_path, "a", encoding="utf-8") as f:
                f.write("\n" + more)
            print("Content appended.")

        elif choice == "3":
            if file_path.exists():
                print("\n--- File Content ---")
                print(file_path.read_text(encoding="utf-8"))
                print("-------------------")
            else:
                print("Error: File not found.")

        elif choice == "4":
            if file_path.exists():
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                # Challenge: Include surname in backup name
                backup_name = f"{file_path.stem}_TRINIDAD_backup_{timestamp}{file_path.suffix}"
                backup_file = file_path.with_name(backup_name)
                shutil.copy2(file_path, backup_file)
                print(f"Backup created: {backup_file.name}")
            else:
                print("Cannot backup. File does not exist.")

        elif choice == "5":
            print("\n--- Listing All Backups ---")
            backups = list(base_dir.glob("*backup*"))
            if backups:
                for b in backups:
                    print(f"- {b.name}")
            else:
                print("No backup files found.")

        elif choice == "6":
            print("Exiting the file manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    file_manager()