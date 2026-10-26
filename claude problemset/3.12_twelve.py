
from xml.dom.minidom import Text


text = '''The ASUS Googlebook 14 (CX9406CAA) starts at a price of $1,299.99.

Retail Availability & Offers

The laptop officially launched on October 4, 2026, and is available through major retail platforms'''

# Calculate text statistics
characters = len(text)
words = len(text.split())
lines = len(text.splitlines())
uppercase_text = text.upper()
longest_line = max(text.splitlines(), key=len)

# Print an aligned report
print("=" * 60)
print("                  TEXT STATISTICS REPORT")
print("=" * 60)
print(f"'Number of characters:' {characters}")
print(f"'Number of words:' {words}")
print(f"'Number of lines:' {lines}")
print(f"'Longest line length:' {len(longest_line)}")
print("-" * 60)
print("UPPERCASE VERSION:")
print(uppercase_text)
print("-" * 60)
print("LONGEST LINE:")
print(longest_line)
print("=" * 60)
# Text stats: for a multi-line string
# print number of characters, words, lines, uppercase version,
# and the longest line — all formatted in one aligned report.
