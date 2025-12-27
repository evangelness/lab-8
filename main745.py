import os

all_items = os.listdir()

files_only = []

for item in all_items:
    if os.path.isfile(item):
        files_only.append(item)

print("Список файлів:", files_only)