import re

text = "My email is test@example.com"
match = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-z]{2,}", text)
if match:
    print("Found email:", match.group())
