import re
password = input("Enter password to check: ")
score = 0
if len(password) >= 8: score += 1
if re.search(r"[A-Z]", password): score += 1
if re.search(r"[0-9]", password): score += 1
if re.search(r"[!@#$%]", password): score += 1
levels = ["Very Weak", "Weak", "Medium", "Strong", "Very Strong"]
print(f"Strength: {levels[score]}")
