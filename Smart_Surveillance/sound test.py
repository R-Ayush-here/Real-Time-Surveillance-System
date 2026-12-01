import os

# Find out exactly where Python thinks it is right now
current_dir = os.path.dirname(os.path.abspath(__file__))
folder_path = os.path.join(current_dir, "Smart_Surveillance")

print(f"\n[?] Python is looking for the folder here:\n{folder_path}\n")

if os.path.exists(folder_path):
    print("[✓] Folder FOUND! Here is exactly what is inside it:")
    # This prints every single file Python can see in that folder
    files = os.listdir(folder_path)
    for file in files:
        print(f"  - {file}")
else:
    print("[X] ERROR: Python cannot find the 'Smart_Surveillance' folder at that location.")