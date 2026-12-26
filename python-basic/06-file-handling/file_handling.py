"""File handling tasks using sample text and CSV files."""

import csv
import os
import shutil


HERE = os.path.dirname(os.path.abspath(__file__))
SAMPLE_DIR = os.path.join(HERE, "sample_data")
OUTPUT_DIR = os.path.join(HERE, "output")


def ensure_output_dir():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    return OUTPUT_DIR


def read_file(path):
    """Read a file and return its contents."""
    with open(path, encoding="utf-8") as file:
        return file.read()


def count_lines(path):
    """Count lines in a file."""
    with open(path, encoding="utf-8") as file:
        return sum(1 for _ in file)


def word_count(path):
    """Count how many times each word appears in a file."""
    counts = {}
    with open(path, encoding="utf-8") as file:
        for line in file:
            words = line.lower().replace(".", "").replace(",", "").split()
            for word in words:
                counts[word] = counts.get(word, 0) + 1
    return counts


def write_sentences(path, sentences=None):
    """Write sentences to a file.

    If sentences is None, ask the user for 5 sentences.
    Otherwise write the given list (useful for tests and demos).
    """
    if sentences is None:
        sentences = []
        print("Enter 5 sentences:")
        for i in range(1, 6):
            sentences.append(input(f"{i}. "))
    with open(path, "w", encoding="utf-8") as file:
        for sentence in sentences:
            file.write(sentence.rstrip() + "\n")
    return path


def append_lines(path, lines):
    """Append a list of strings to an existing file."""
    with open(path, "a", encoding="utf-8") as file:
        for line in lines:
            file.write(line.rstrip() + "\n")
    return path


def lines_containing(path, word):
    """Return only the lines that contain a specific word."""
    matches = []
    needle = word.lower()
    with open(path, encoding="utf-8") as file:
        for line in file:
            if needle in line.lower():
                matches.append(line.rstrip("\n"))
    return matches


def replace_word(path, old_word, new_word, output_path=None):
    """Replace a word in a file and save the result."""
    with open(path, encoding="utf-8") as file:
        content = file.read()
    updated = content.replace(old_word, new_word)
    target = output_path or path
    with open(target, "w", encoding="utf-8") as file:
        file.write(updated)
    return target


def merge_files(first_path, second_path, output_path):
    """Merge two text files into a third."""
    with open(output_path, "w", encoding="utf-8") as output:
        for path in (first_path, second_path):
            with open(path, encoding="utf-8") as source:
                output.write(source.read())
    return output_path


def read_csv_formatted(path):
    """Read a CSV file and return formatted rows."""
    rows = []
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            rows.append(
                f"{row['name']:10} | {row['department']:5} | {row['marks']}"
            )
    header = f"{'name':10} | {'dept':5} | marks"
    return [header, "-" * len(header)] + rows


def backup_file(source_path, backup_path):
    """Copy a file's contents to another file as a backup."""
    shutil.copyfile(source_path, backup_path)
    return backup_path


def main():
    ensure_output_dir()
    notes = os.path.join(SAMPLE_DIR, "notes.txt")
    more_notes = os.path.join(SAMPLE_DIR, "more_notes.txt")
    csv_path = os.path.join(SAMPLE_DIR, "students.csv")

    print("1. File contents:")
    print(read_file(notes))

    print("2. Line count:", count_lines(notes))
    print("3. Word counts:", word_count(notes))

    sentences_path = os.path.join(OUTPUT_DIR, "sentences.txt")
    write_sentences(
        sentences_path,
        [
            "I practised file handling.",
            "Writing files is simple in Python.",
            "Reading files is just as useful.",
            "Always close a file after use.",
            "Sample data keeps the demo easy.",
        ],
    )
    print("4. Wrote 5 sentences to", sentences_path)

    append_lines(sentences_path, ["This line was appended later."])
    print("5. Appended a line to the sentences file.")

    print("6. Lines containing 'Python':")
    for line in lines_containing(notes, "Python"):
        print("  ", line)

    replaced_path = os.path.join(OUTPUT_DIR, "notes_replaced.txt")
    replace_word(notes, "Python", "Coding", replaced_path)
    print("7. Replaced 'Python' with 'Coding' in", replaced_path)

    merged_path = os.path.join(OUTPUT_DIR, "merged.txt")
    merge_files(notes, more_notes, merged_path)
    print("8. Merged files into", merged_path)

    print("9. CSV contents:")
    for line in read_csv_formatted(csv_path):
        print("  ", line)

    backup_path = os.path.join(OUTPUT_DIR, "notes_backup.txt")
    backup_file(notes, backup_path)
    print("10. Backup saved to", backup_path)


if __name__ == "__main__":
    main()
