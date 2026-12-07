import shutil, os, datetime
source = input("Folder to backup: ")
date = datetime.datetime.now().strftime("%Y-%m-%d")
backup = f"{source}_backup_{date}"
shutil.copytree(source, backup)
print(f"Backup done: {backup}")
