# Python mein Regular Expression  ke liye re module use hota hai.

import re

text = "I am learning Python programming"

result = re.search("Python", text)

if result:
    print("Word Found!")
else:
    print("Word Not Found!")

# re.search() – Text mein given word search karta hai. 

import re

text = "My mobile number is 9876543210"

result = re.findall(r"\d{10}", text)

print(result)


# re.findall() – Text mein matching patterns find karta hai.
# \d – Kisi bhi digit (0–9) ko represent karta hai.
# {10} – Exactly 10 digits ko match karta hai.
# r – Raw string notation hai.

import re

text = "My age is 20 and my brother age is 15"

result = re.findall(r"\d+", text)

print(result)