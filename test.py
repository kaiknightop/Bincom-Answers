"""
Bincom Python Basic Developer Test
Put this file in the same folder as python_class_question.html and run:
    python bincom_test.py
"""
import re
import random
import statistics
from collections import Counter

HTML_FILE = "python_class_question.html"



# Step 1: read the HTML and extract every colour

def get_colours(path=HTML_FILE):
    with open(path, encoding="utf-8") as f:
        html = f.read()

    colours = []
    # each table row: <td>DAY</td> <td>COLOUR, COLOUR, ...</td>
    rows = re.findall(r"<tr>\s*<td>(.*?)</td>\s*<td>(.*?)</td>\s*</tr>", html, re.S)
    for day, colour_text in rows:
        for c in colour_text.split(","):
            colours.append(c.strip().upper())
    return colours


colours = get_colours()
freq = Counter(colours)
total = len(colours)

print("Total shirts counted:", total)
print("Frequencies:", dict(freq))


# Q1. Mean colour
# Colours are not numbers, so we take the average frequency and
# pick the colour whose frequency is closest to it.

mean_freq = sum(freq.values()) / len(freq)
mean_colour = min(freq, key=lambda c: abs(freq[c] - mean_freq))
print(f"\nQ1. Mean frequency = {mean_freq:.2f}; mean colour = {mean_colour}")


# Q2. Colour worn the most

most_worn, most_count = freq.most_common(1)[0]
print(f"Q2. Most worn colour = {most_worn} ({most_count} times)")


# Q3. Median colour
# Sort every shirt colour by frequency, then take the middle shirt.

sorted_colours = sorted(colours, key=lambda c: (freq[c], c))
median_colour = sorted_colours[len(sorted_colours) // 2]
print(f"Q3. Median colour = {median_colour}")


# Q4. BONUS: variance of the frequencies

variance = statistics.variance(freq.values())
print(f"Q4. Variance of the frequencies = {variance:.2f}")


# Q5. BONUS: probability that a random colour is red

p_red = freq["RED"] / total
print(f"Q5. P(red) = {freq['RED']}/{total} = {p_red:.4f}")



# Q6. Save colours and frequencies in PostgreSQL
# Needs:  pip install psycopg2-binary
# Edit the connection details below, then call save_to_postgres()

def save_to_postgres():
    import psycopg2

    conn = psycopg2.connect(
        host="localhost",
        dbname="bincom_test",   # create this database first
        user="postgres",
        password="your_password",
    )
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS colour_frequencies (
            colour    VARCHAR(50) PRIMARY KEY,
            frequency INTEGER NOT NULL
        )
        """
    )
    for colour, count in freq.items():
        cur.execute(
            """
            INSERT INTO colour_frequencies (colour, frequency)
            VALUES (%s, %s)
            ON CONFLICT (colour) DO UPDATE SET frequency = EXCLUDED.frequency
            """,
            (colour, count),
        )
    conn.commit()
    cur.close()
    conn.close()
    print("Q6. Saved to PostgreSQL.")


# save_to_postgres()   # <- uncomment once your database is set up



# Q7. BONUS: recursive search

def recursive_search(numbers, target, index=0):
    """Return the index of target in numbers, or -1 if not found."""
    if index >= len(numbers):          # base case: ran out of items
        return -1
    if numbers[index] == target:       # base case: found it
        return index
    return recursive_search(numbers, target, index + 1)   # recursive step


sample = [4, 8, 15, 16, 23, 42]
# For real use: target = int(input("Enter a number to search for: "))
target = 23
print(f"\nQ7. Searching {sample} for {target} -> index {recursive_search(sample, target)}")


# Q8. Random 4-digit binary number -> base 10

binary = "".join(random.choice("01") for _ in range(4))
print(f"Q8. Binary {binary} = {int(binary, 2)} in base 10")



# Q9. Sum of the first 50 Fibonacci numbers
# (sequence starts 0, 1, 1, 2, 3, ...)

def sum_fibonacci(n):
    a, b = 0, 1
    total = 0
    for _ in range(n):
        total += a
        a, b = b, a + b
    return total


print(f"Q9. Sum of the first 50 Fibonacci numbers = {sum_fibonacci(50)}")