import os

project_structure = [
    
    "data/",
    "logs/",
    "src/",
    "src/Components/",
    "src/Pipelines/"    
]

files = [
    ".gitignore",
    "app.py",
    "main.py",
    "README.md",
    "requirements.txt",
    "src/__init__.py",
    "src/Components/__init__.py",
    "src/Pipelines/__init__.py"
]

def create_folders():
    for folder in project_structure:
        os.makedirs(folder, exist_ok=True)
        print(f"Created Folder --> {folder}")

def create_files():
    for file in files:
        if not os.path.exists(file):
            with open(file, "w") as f:
                pass
            print(f"Created File --> {file}")
        else:
            print(f"File Already Exists --> {file}")

if __name__ == "__main__":
    create_folders()
    create_files()
    print("\n✨ Project Structure Ready!")
