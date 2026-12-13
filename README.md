# Character to ASCII Converter (Python)

A simple Python command-line program that converts a single character into its corresponding numeric Unicode code point using `ord()`.

## How It Works

1. Prompts the user to enter a single character.
2. Checks that the input contains exactly one character.
3. Uses Python's built-in `ord()` function to obtain its numeric code point.
4. Displays the character and its corresponding value.
5. Raises and handles a `ValueError` if the input contains more than one character or is empty.

## Usage

Run the script:

```bash
python char_to_ascii.py
```

## Example Outputs

```text
Enter a single character: A
ord('A') = 65
```

```text
Enter a single character: a
ord('a') = 97
```

```text
Enter a single character: 7
ord('7') = 55
```

```text
Enter a single character: AB
Expected a single character.
```

## Technical Details

- **Language:** Python 3
- **Function:** `char_to_ascii(ch)`
- **Built-in function:** `ord()`
- **Input validation:** Checks character length using `len()`.
- **Error handling:** Uses `ValueError` and `try-except`.
- **Return type:** Integer.
- **Time complexity:** O(1)
- **Space complexity:** O(1)

**Note:** Python's `ord()` returns a Unicode code point, not strictly an ASCII value. ASCII covers only characters in the range 0–127.
