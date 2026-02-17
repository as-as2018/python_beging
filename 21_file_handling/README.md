# File Handling

**Definition:** File handling allows you to work with files on your computer - reading data from files, writing data to files, and managing files and directories through Python programs.

---

## Table of Contents
1. [Opening Files](#1-opening-files)
2. [Reading Files](#2-reading-files)
3. [Writing Files](#3-writing-files)
4. [Appending to Files](#4-appending-to-files)
5. [Deleting Files and Directories](#5-deleting-files-and-directories)
6. [File Modes](#6-file-modes)
7. [Working with Binary Files](#7-working-with-binary-files)
8. [Working with CSV Files](#8-working-with-csv-files)
9. [Working with JSON Files](#9-working-with-json-files)
10. [Exception Handling](#10-exception-handling)
11. [Practical Examples](#11-practical-examples)

---

## 1. Opening Files

**Definition:** The `open()` function opens a file and returns a file object. Always use the `with` statement to ensure the file is properly closed.

**Syntax:**
```python
open(file, mode='r', encoding=None)
```

**Parameters:**
- `file`: Path to the file (string)
- `mode`: How to open the file (read, write, append, etc.)
- `encoding`: Character encoding (usually 'utf-8')

**Example:**
```python
# Basic file opening (not recommended - manual closing required)
f = open('file.txt', 'r')
content = f.read()
f.close()  # Must manually close

# Recommended: Using 'with' statement (automatically closes)
with open('file.txt', 'r', encoding='utf-8') as f:
    content = f.read()
# File is automatically closed here
```

---

## 2. Reading Files

### read() - Read Entire File
**Definition:** Reads the entire file content as a single string.

**Syntax:** `file.read(size=-1)`

**Example:**
```python
# Read entire file
with open('data.txt', 'r', encoding='utf-8') as f:
    content = f.read()
    print(content)

# Read first N characters
with open('data.txt', 'r', encoding='utf-8') as f:
    first_100_chars = f.read(100)
    print(first_100_chars)
```

### readline() - Read Single Line
**Definition:** Reads one line from the file. Each call reads the next line.

**Syntax:** `file.readline(size=-1)`

**Example:**
```python
with open('data.txt', 'r', encoding='utf-8') as f:
    line1 = f.readline()  # Read first line
    line2 = f.readline()  # Read second line
    print(f"Line 1: {line1}")
    print(f"Line 2: {line2}")
```

### readlines() - Read All Lines
**Definition:** Reads all lines and returns them as a list.

**Syntax:** `file.readlines()`

**Example:**
```python
with open('data.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()
    for i, line in enumerate(lines, 1):
        print(f"Line {i}: {line.strip()}")
```

### Iterating Over File (Recommended)
**Example:**
```python
# Most efficient way to read file line by line
with open('data.txt', 'r', encoding='utf-8') as f:
    for line in f:
        print(line.strip())  # strip() removes newline characters
```

### Check if File Exists Before Reading
**Example:**
```python
import os

filename = 'data.txt'
if os.path.exists(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
        print(content)
else:
    print(f"File {filename} does not exist")
```

---

## 3. Writing Files

### write() - Write String to File
**Definition:** Writes a string to the file. Creates a new file if it doesn't exist. Overwrites existing content.

**Syntax:** `file.write(string)`

**Mode:** `'w'` (write mode)

**Example:**
```python
# Write to file (overwrites existing content)
with open('output.txt', 'w', encoding='utf-8') as f:
    f.write('Hello, World!\n')
    f.write('This is a new line.\n')

# Write multiple lines at once
lines = ['First line\n', 'Second line\n', 'Third line\n']
with open('output.txt', 'w', encoding='utf-8') as f:
    f.writelines(lines)
```

### Creating New File
**Example:**
```python
# Create a new file and write content
filename = 'newfile.txt'
with open(filename, 'w', encoding='utf-8') as f:
    f.write('This is a new file created by Python.\n')
    f.write(f'Created successfully: {filename}')

print(f"File '{filename}' created successfully")
```

### Writing Numbers and Data
**Example:**
```python
# Write numbers (must convert to string)
with open('numbers.txt', 'w', encoding='utf-8') as f:
    for i in range(1, 11):
        f.write(f"{i}\n")

# Write formatted data
data = {
    'name': 'Alice',
    'age': 30,
    'city': 'New York'
}

with open('person.txt', 'w', encoding='utf-8') as f:
    for key, value in data.items():
        f.write(f"{key}: {value}\n")
```

---

## 4. Appending to Files

**Definition:** Append mode adds content to the end of a file without deleting existing content.

**Mode:** `'a'` (append mode)

**Example:**
```python
# Append to existing file
with open('log.txt', 'a', encoding='utf-8') as f:
    f.write('New log entry\n')
    f.write('Another entry\n')

# Append with timestamp
from datetime import datetime

with open('activity.log', 'a', encoding='utf-8') as f:
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    f.write(f'[{timestamp}] User logged in\n')
```

### Read and Append Mode ('a+')
**Example:**
```python
# Read and append mode
with open('data.txt', 'a+', encoding='utf-8') as f:
    # Move to beginning to read
    f.seek(0)
    content = f.read()
    print("Current content:", content)
    
    # Append new content
    f.write('Appended line\n')
```

---

## 5. Deleting Files and Directories

### Deleting Files
**Definition:** Use the `os` module to remove files from the file system.

**Syntax:** `os.remove(path)`

**Example:**
```python
import os

# Delete a file
filename = 'temp.txt'
if os.path.exists(filename):
    os.remove(filename)
    print(f"File '{filename}' deleted successfully")
else:
    print(f"File '{filename}' does not exist")
```

### Deleting Empty Directories
**Syntax:** `os.rmdir(path)`

**Example:**
```python
import os

# Remove empty directory
directory = 'temp_folder'
if os.path.exists(directory):
    os.rmdir(directory)
    print(f"Directory '{directory}' deleted")
else:
    print(f"Directory '{directory}' does not exist")
```

### Deleting Non-Empty Directories
**Syntax:** `shutil.rmtree(path)`

**Example:**
```python
import shutil
import os

# Delete directory with all its contents
directory = 'old_folder'
if os.path.exists(directory):
    shutil.rmtree(directory)
    print(f"Directory '{directory}' and all contents deleted")
else:
    print(f"Directory '{directory}' does not exist")
```

### Creating Directories
**Example:**
```python
import os

# Create single directory
os.mkdir('new_folder')

# Create nested directories
os.makedirs('parent/child/grandchild', exist_ok=True)
# exist_ok=True prevents error if directory exists
```

### Renaming/Moving Files
**Example:**
```python
import os

# Rename file
os.rename('old_name.txt', 'new_name.txt')

# Move file to different directory
os.rename('file.txt', 'backup/file.txt')
```

---

## 6. File Modes

**Definition:** File modes specify how a file should be opened.

| Mode | Description | Creates File | Overwrites |
|------|-------------|--------------|------------|
| `'r'` | Read (default) | No | No |
| `'w'` | Write | Yes | Yes |
| `'a'` | Append | Yes | No |
| `'x'` | Exclusive creation | Yes | Error if exists |
| `'r+'` | Read and Write | No | No |
| `'w+'` | Write and Read | Yes | Yes |
| `'a+'` | Append and Read | Yes | No |
| `'rb'` | Read binary | No | No |
| `'wb'` | Write binary | Yes | Yes |
| `'ab'` | Append binary | Yes | No |

**Example:**
```python
# Read mode (default)
with open('file.txt', 'r') as f:
    content = f.read()

# Write mode (creates or overwrites)
with open('file.txt', 'w') as f:
    f.write('New content')

# Append mode (adds to end)
with open('file.txt', 'a') as f:
    f.write('More content')

# Exclusive creation (fails if file exists)
try:
    with open('new.txt', 'x') as f:
        f.write('Created exclusively')
except FileExistsError:
    print("File already exists")

# Read and write mode
with open('file.txt', 'r+') as f:
    content = f.read()
    f.write('\nAdded text')
```

---

## 7. Working with Binary Files

**Definition:** Binary mode is used for non-text files (images, videos, executables, etc.).

**Example:**
```python
# Read binary file (e.g., image)
with open('image.jpg', 'rb') as f:
    binary_data = f.read()
    print(f"File size: {len(binary_data)} bytes")

# Write binary file (copy image)
with open('image.jpg', 'rb') as source:
    with open('image_copy.jpg', 'wb') as destination:
        destination.write(source.read())
print("Image copied successfully")

# Read binary file in chunks (for large files)
with open('large_file.bin', 'rb') as f:
    chunk_size = 1024  # 1 KB
    while True:
        chunk = f.read(chunk_size)
        if not chunk:
            break
        # Process chunk
        print(f"Read {len(chunk)} bytes")
```

---

## 8. Working with CSV Files

**Definition:** CSV (Comma-Separated Values) files store tabular data. Python's `csv` module handles CSV operations.

### Reading CSV Files
**Example:**
```python
import csv

# Read CSV file
with open('data.csv', 'r', encoding='utf-8') as f:
    csv_reader = csv.reader(f)
    
    # Read header
    header = next(csv_reader)
    print(f"Header: {header}")
    
    # Read data rows
    for row in csv_reader:
        print(row)

# Read CSV as dictionary
with open('data.csv', 'r', encoding='utf-8') as f:
    csv_reader = csv.DictReader(f)
    
    for row in csv_reader:
        print(f"Name: {row['name']}, Age: {row['age']}")
```

### Writing CSV Files
**Example:**
```python
import csv

# Write CSV file
data = [
    ['Name', 'Age', 'City'],
    ['Alice', '30', 'New York'],
    ['Bob', '25', 'Los Angeles'],
    ['Charlie', '35', 'Chicago']
]

with open('people.csv', 'w', newline='', encoding='utf-8') as f:
    csv_writer = csv.writer(f)
    csv_writer.writerows(data)

# Write CSV using dictionary
data = [
    {'name': 'Alice', 'age': 30, 'city': 'New York'},
    {'name': 'Bob', 'age': 25, 'city': 'Los Angeles'}
]

with open('people.csv', 'w', newline='', encoding='utf-8') as f:
    fieldnames = ['name', 'age', 'city']
    csv_writer = csv.DictWriter(f, fieldnames=fieldnames)
    
    csv_writer.writeheader()
    csv_writer.writerows(data)
```

---

## 9. Working with JSON Files

**Definition:** JSON (JavaScript Object Notation) is a popular format for storing and exchanging data. Python's `json` module handles JSON operations.

### Reading JSON Files
**Example:**
```python
import json

# Read JSON file
with open('data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
    print(data)
    print(f"Name: {data['name']}")
    print(f"Age: {data['age']}")
```

### Writing JSON Files
**Example:**
```python
import json

# Python dictionary
data = {
    'name': 'Alice',
    'age': 30,
    'city': 'New York',
    'hobbies': ['reading', 'coding', 'hiking']
}

# Write to JSON file
with open('person.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4)

# Pretty print with indentation
with open('person.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4, ensure_ascii=False)
```

### Working with JSON Arrays
**Example:**
```python
import json

# List of dictionaries
users = [
    {'id': 1, 'name': 'Alice', 'email': 'alice@example.com'},
    {'id': 2, 'name': 'Bob', 'email': 'bob@example.com'},
    {'id': 3, 'name': 'Charlie', 'email': 'charlie@example.com'}
]

# Write to JSON
with open('users.json', 'w', encoding='utf-8') as f:
    json.dump(users, f, indent=2)

# Read from JSON
with open('users.json', 'r', encoding='utf-8') as f:
    loaded_users = json.load(f)
    for user in loaded_users:
        print(f"ID: {user['id']}, Name: {user['name']}")
```

---

## 10. Exception Handling

**Definition:** Handle errors that may occur during file operations using try-except blocks.

### Common File Exceptions
- `FileNotFoundError`: File doesn't exist
- `PermissionError`: No permission to access file
- `IsADirectoryError`: Expected file, got directory
- `IOError`: General I/O operation failure

**Example:**
```python
# Basic exception handling
try:
    with open('nonexistent.txt', 'r') as f:
        content = f.read()
except FileNotFoundError:
    print("Error: File not found")
except PermissionError:
    print("Error: Permission denied")
except Exception as e:
    print(f"An error occurred: {e}")

# Handling multiple exceptions
filename = 'data.txt'
try:
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
        print(content)
except FileNotFoundError:
    print(f"Error: '{filename}' not found")
    # Create the file
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("Default content\n")
    print(f"Created '{filename}' with default content")
except PermissionError:
    print(f"Error: No permission to read '{filename}'")
except UnicodeDecodeError:
    print(f"Error: Unable to decode '{filename}' with utf-8")
except Exception as e:
    print(f"Unexpected error: {e}")
finally:
    print("File operation completed")
```

### Safe File Deletion
**Example:**
```python
import os

def safe_delete(filename):
    """Safely delete a file with error handling"""
    try:
        if os.path.exists(filename):
            os.remove(filename)
            print(f"Successfully deleted '{filename}'")
            return True
        else:
            print(f"File '{filename}' does not exist")
            return False
    except PermissionError:
        print(f"Permission denied: Cannot delete '{filename}'")
        return False
    except Exception as e:
        print(f"Error deleting '{filename}': {e}")
        return False

# Usage
safe_delete('temp.txt')
```

---

## 11. Practical Examples

### Example 1: Simple Text File Logger
```python
from datetime import datetime

class FileLogger:
    def __init__(self, log_file='application.log'):
        self.log_file = log_file
    
    def log(self, message, level='INFO'):
        """Write log message to file"""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log_entry = f"[{timestamp}] [{level}] {message}\n"
        
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(log_entry)
    
    def read_logs(self):
        """Read all logs"""
        try:
            with open(self.log_file, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            return "No logs found"

# Usage
logger = FileLogger()
logger.log("Application started")
logger.log("Processing data", "INFO")
logger.log("An error occurred", "ERROR")

print(logger.read_logs())
```

### Example 2: File Statistics
```python
import os

def file_stats(filename):
    """Get statistics about a file"""
    try:
        if not os.path.exists(filename):
            return f"File '{filename}' does not exist"
        
        stats = {
            'size_bytes': os.path.getsize(filename),
            'size_kb': os.path.getsize(filename) / 1024,
            'size_mb': os.path.getsize(filename) / (1024 * 1024),
            'is_file': os.path.isfile(filename),
            'is_dir': os.path.isdir(filename),
            'absolute_path': os.path.abspath(filename)
        }
        
        # Count lines if text file
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                lines = f.readlines()
                stats['line_count'] = len(lines)
                stats['word_count'] = sum(len(line.split()) for line in lines)
                stats['char_count'] = sum(len(line) for line in lines)
        except:
            stats['line_count'] = 'N/A (not a text file)'
        
        return stats
    except Exception as e:
        return f"Error: {e}"

# Usage
stats = file_stats('data.txt')
for key, value in stats.items():
    print(f"{key}: {value}")
```

### Example 3: File Backup System
```python
import shutil
from datetime import datetime
import os

def backup_file(filename, backup_dir='backups'):
    """Create a backup of a file with timestamp"""
    try:
        # Create backup directory if it doesn't exist
        os.makedirs(backup_dir, exist_ok=True)
        
        # Generate backup filename with timestamp
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        base_name = os.path.basename(filename)
        name, ext = os.path.splitext(base_name)
        backup_name = f"{name}_{timestamp}{ext}"
        backup_path = os.path.join(backup_dir, backup_name)
        
        # Copy file
        shutil.copy2(filename, backup_path)
        print(f"Backup created: {backup_path}")
        return backup_path
    except FileNotFoundError:
        print(f"Error: '{filename}' not found")
        return None
    except Exception as e:
        print(f"Backup failed: {e}")
        return None

# Usage
backup_file('important_data.txt')
```

### Example 4: CSV to JSON Converter
```python
import csv
import json

def csv_to_json(csv_file, json_file):
    """Convert CSV file to JSON format"""
    try:
        data = []
        
        # Read CSV
        with open(csv_file, 'r', encoding='utf-8') as f:
            csv_reader = csv.DictReader(f)
            for row in csv_reader:
                data.append(row)
        
        # Write JSON
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
        
        print(f"Converted {csv_file} to {json_file}")
        print(f"Total records: {len(data)}")
    except FileNotFoundError:
        print(f"Error: '{csv_file}' not found")
    except Exception as e:
        print(f"Conversion failed: {e}")

# Usage
csv_to_json('data.csv', 'data.json')
```

### Example 5: File Search and Replace
```python
def search_and_replace(filename, search_text, replace_text):
    """Search and replace text in a file"""
    try:
        # Read file content
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Count occurrences
        count = content.count(search_text)
        
        if count == 0:
            print(f"'{search_text}' not found in '{filename}'")
            return
        
        # Replace text
        new_content = content.replace(search_text, replace_text)
        
        # Write back to file
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print(f"Replaced {count} occurrence(s) of '{search_text}' with '{replace_text}'")
    except FileNotFoundError:
        print(f"Error: '{filename}' not found")
    except Exception as e:
        print(f"Error: {e}")

# Usage
search_and_replace('document.txt', 'old_text', 'new_text')
```

### Example 6: Directory File Listing
```python
import os

def list_files(directory='.', extension=None):
    """List all files in a directory"""
    try:
        files = []
        for item in os.listdir(directory):
            full_path = os.path.join(directory, item)
            if os.path.isfile(full_path):
                if extension is None or item.endswith(extension):
                    size = os.path.getsize(full_path)
                    files.append({
                        'name': item,
                        'path': full_path,
                        'size': size,
                        'size_kb': round(size / 1024, 2)
                    })
        
        # Sort by size (descending)
        files.sort(key=lambda x: x['size'], reverse=True)
        
        print(f"Files in '{directory}':")
        for f in files:
            print(f"  {f['name']} - {f['size_kb']} KB")
        
        return files
    except FileNotFoundError:
        print(f"Directory '{directory}' not found")
        return []
    except Exception as e:
        print(f"Error: {e}")
        return []

# Usage
list_files('.', '.txt')  # List all .txt files
```

---

## Summary Table

| Operation | Syntax | Example |
|-----------|--------|---------|
| **Read entire file** | `f.read()` | `with open('f.txt', 'r') as f: content = f.read()` |
| **Read line** | `f.readline()` | `line = f.readline()` |
| **Read all lines** | `f.readlines()` | `lines = f.readlines()` |
| **Write to file** | `f.write()` | `with open('f.txt', 'w') as f: f.write('text')` |
| **Append to file** | mode `'a'` | `with open('f.txt', 'a') as f: f.write('more')` |
| **Delete file** | `os.remove()` | `os.remove('file.txt')` |
| **Delete directory** | `os.rmdir()` | `os.rmdir('folder')` |
| **Create directory** | `os.mkdir()` | `os.mkdir('new_folder')` |
| **Check if exists** | `os.path.exists()` | `if os.path.exists('file.txt'):` |
| **Rename file** | `os.rename()` | `os.rename('old.txt', 'new.txt')` |

---

## Best Practices

1. **Always use `with` statement** - Ensures files are properly closed
2. **Specify encoding** - Use `encoding='utf-8'` for text files
3. **Handle exceptions** - Use try-except blocks for robust code
4. **Check file existence** - Before reading or deleting
5. **Use appropriate modes** - Choose the right mode for your operation
6. **Close files properly** - `with` does this automatically
7. **Use absolute paths** - When working across directories
8. **Validate input** - Check user-provided file paths
9. **Handle large files** - Read in chunks for memory efficiency
10. **Backup important files** - Before modifying them
