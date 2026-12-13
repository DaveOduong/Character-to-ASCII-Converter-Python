def char_to_ascii(ch):
    if len(ch) != 1:
        raise ValueError("Expected a single character.")
    return ord(ch)


if __name__ == "__main__":
    ch = input("Enter a single character: ")
    try:
        print(f"ord({ch!r}) = {char_to_ascii(ch)}")
    except ValueError as e:
        print(e)
