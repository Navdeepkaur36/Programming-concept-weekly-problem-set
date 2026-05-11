def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if not (2 <= len(s) <= 6):
        return False

    
    if not (s[0].isalpha() and s[1].isalpha()):
        return False

    
    if not s.isalnum():
        return False

    seen_digit = False

    for i, char in enumerate(s):
        if char.isdigit():
            if not seen_digit:
                seen_digit = True
                if char == "0":
                    return False
        else:
            if seen_digit:
                return False

    return True


if __name__ == "__main__":
    main()