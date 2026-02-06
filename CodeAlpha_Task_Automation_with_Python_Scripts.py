
import os
import re

input_file = "input.txt"
output_file = "emails.txt"

# Step 1: Check if input file exists
if not os.path.exists(input_file):
    print("❌ Input file does not exist.")
    exit()

# Step 2: Read file content
with open(input_file, "r", encoding="utf-8") as file:
    content = file.read()

# Step 3: Regular expression for email extraction
email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

emails = re.findall(email_pattern, content)

# Step 4: Remove duplicate emails
unique_emails = set(emails)

# Step 5: Save emails to output file
with open(output_file, "w", encoding="utf-8") as file:
    for email in unique_emails:
        file.write(email + "\n")

print("✅ Email extraction completed successfully!")
print(f"📧 Total emails found: {len(unique_emails)}")
print(f"📁 Saved to: {output_file}")