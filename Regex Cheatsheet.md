# Regex Cheatsheet

Nov 29, 2026 · @chirag

## Building blocks

In Python, start with `import re` and write patterns as raw strings: `r"..."`.

| Pattern | Means | Example |
| --- | --- | --- |
| `[wW]` | either character | `[wW]oodchuck` |
| `[A-Z]` `[a-z]` `[0-9]` | one character in the range | `[0-9]` finds 1 in "Chapter 1" |
| `[^A-Z]` | any character **not** listed | `[^.]` is any non-period |
| `a\|b` | a or b | `groundhog\|woodchuck` |
| `.` | any character (not newline) | `beg.n`: begin, begun |
| `?` | 0 or 1 of previous | `woodchucks?` |
| `*` | 0 or more of previous | `to*`: t, to, too |
| `+` | 1 or more of previous | `to+`: to, too |
| `^` | start of text | `^[A-Z]` |
| `$` | end of text | `\.$` ends with a period |
| `\.` | a literal period | `U\.S\.` |
| `\d` / `\D` | digit / non-digit | `\d+`: 451 |
| `\w` / `\W` | letter, digit or \_ / anything else | `\w+`: a word |
| `\s` / `\S` | whitespace / non-whitespace | `\s+` |
| `\b` | word boundary | `\b[tT]he\b` skips "other" |
| `(...)` then `\1` | capture a group, reuse it | `the (.*)er they \1` |
| `(?:...)` | group without capturing | `(?:some\|a few) cats` |
| `(?=...)` | must be followed by | `\d+(?=%)` |
| `(?!...)` | must not be followed by | `^(?!Volcano)[A-Za-z]+` |

## Patterns from the slides

Copy a line and change `text` to your own string.

```python
# The word "the" or "The" only
re.findall(r"\b[tT]he\b", text)

# Capitalized words
re.findall(r"\b[A-Z][a-zA-Z]*\b", text)

# Standalone integers (skips the digits in NLP101)
re.findall(r"\b\d+\b", text)

# Words ending in "ing"
re.findall(r"\b\w+ing\b", text)

# Email addresses
re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", text)

# Dates as DD/MM/YYYY (checks the shape, not whether the date is real)
re.findall(r"\b\d{2}/\d{2}/\d{4}\b", text)

# Replace a word
re.sub(r"colour", "color", text)

# Put <> around numbers: 35 -> <35>
re.sub(r"(\d+)", r"<\1>", text)

# First word of each line, unless it starts with "Volcano"
re.findall(r"^(?!Volcano)[A-Za-z]+", text, re.M)

# ELIZA-style reply (applies when the phrase is found)
re.sub(r".*\bI(?:'M| AM) (depressed|sad)\b.*",
       r"I AM SORRY TO HEAR YOU ARE \1", text, flags=re.I)
```

The NLTK tokenizer from the slides, written with `(?:...)` groups so it also works with `re.findall`:

```python
pattern = r'''(?x)              # allow spaces and comments
    (?:[A-Z]\.)+                # abbreviations: U.S.A.
  | \$?\d+(?:\.\d+)?%?          # money, percentages: $12.40, 82%
  | \w+(?:-\w+)*                # words, hyphenated words
  | \.\.\.                      # ellipsis
  | [][.,;"'?():_`-]            # single punctuation marks
'''
re.findall(pattern, text)
```

## Commonly needed extras

These cover everyday cases and are deliberately simple, not strict validators.

```python
# URLs, without trailing punctuation
[u.rstrip(".,;:!?") for u in re.findall(r"https?://\S+", text)]

# Indian 10-digit mobile number (no +91 or spaces)
re.findall(r"\b[6-9]\d{9}\b", text)

# Integers and decimals, including negatives
re.findall(r"-?\d+(?:\.\d+)?", text)

# Times: 10:30 or 10:30 AM
re.findall(r"\b\d{1,2}:\d{2}(?:\s?[AP]M)?", text)

# Hashtags and @mentions (skips the @ inside emails)
re.findall(r"(?<!\w)#\w+", text)
re.findall(r"(?<!\w)@\w+", text)

# Collapse extra spaces and newlines
re.sub(r"\s+", " ", text).strip()

# Remove punctuation
re.sub(r"[^\w\s]", "", text)
```

`{4}` means exactly 4 times, `{1,2}` means 1 to 2 times, and `(?<!\w)` means "not preceded by a word character".

| Function | Use it to |
| --- | --- |
| `re.findall` | get all matches as a list |
| `re.search` | get the first match anywhere, or `None` |
| `re.sub` | replace matches |
| `re.split` | split text at matches |
