import os, shutil
temp = os.getenv('TEMP')
count = 0
for file in os.listdir(temp):
    try:
        path = os.path.join(temp, file)
        if os.path.isfile(path):
            os.remove(path); count += 1
    except: pass
print(f"Cleaned {count} temp files!")
