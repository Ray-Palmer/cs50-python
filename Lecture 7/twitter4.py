import re

url = input("URL: ").strip()

# --- (?:...) non-capturing version of a group
if matches := re.search(r"^https?://(?:www\.)?twitter\.com/([a-z0-9_]+)", url, re.IGNORECASE):
    print("Username:", matches.group(1))
