"""
CodeAlpha Python Programming Internship - Task 3: Task Automation with Python Scripts

Automates extracting all unique email addresses from a .txt file
and saving them cleanly into a new output file using regular expressions.
"""

import os
import re
import sys

EMAIL_PATTERN = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"


def extract_emails(input_path, output_path):
    """Read input_path, extract unique emails, and write them to output_path."""
    if not os.path.isfile(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")

    with open(input_path, "r", encoding="utf-8") as infile:
        content = infile.read()

    # Find all matches and remove duplicates while keeping sorted order
    matches = re.findall(EMAIL_PATTERN, content)
    unique_emails = sorted(set(email.lower() for email in matches))

    with open(output_path, "w", encoding="utf-8") as outfile:
        for email in unique_emails:
            outfile.write(email + "\n")

    return unique_emails


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    default_input = os.path.join(script_dir, "sample_text.txt")
    default_output = os.path.join(script_dir, "extracted_emails.txt")

    print("=== Email Extractor Automation Script ===")

    if len(sys.argv) >= 3:
        input_path = sys.argv[1]
        output_path = sys.argv[2]
    else:
        user_input = input(f"Input .txt file path [default: sample_text.txt]: ").strip()
        user_output = input(f"Output .txt file path [default: extracted_emails.txt]: ").strip()
        input_path = user_input if user_input else default_input
        output_path = user_output if user_output else default_output

    try:
        emails = extract_emails(input_path, output_path)
    except FileNotFoundError as error:
        print(f"Error: {error}")
        sys.exit(1)

    print(f"\nFound {len(emails)} unique email address(es):")
    for email in emails:
        print(f"  - {email}")
    print(f"\nSaved extracted emails to: {output_path}")


if __name__ == "__main__":
    main()
