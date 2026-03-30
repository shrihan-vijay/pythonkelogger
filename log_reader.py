# log_reader.py
# analyzes logged key data

def analyze_log(filename):
    total_keys = 0
    spaces = 0
    enters = 0
    shifts = 0
    letters = 0
    numbers = 0
    specials = 0

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            total_keys += 1

            if "Key.space" in line:
                spaces += 1
            elif "Key.enter" in line:
                enters += 1
            elif "Key.shift" in line:
                shifts += 1
            elif "SpecialKey" in line:
                specials += 1
            elif "'" in line:
                value = line.split("'")[1]
                if value.isalpha():
                    letters += 1
                elif value.isdigit():
                    numbers += 1

    print("----- Log Analysis -----")
    print("Total keys:", total_keys)
    print("Letters:", letters)
    print("Numbers:", numbers)
    print("Spaces:", spaces)
    print("Enters:", enters)
    print("Shifts:", shifts)
    print("Special keys:", specials)


def main():
    filename = "logged_keys.txt"
    analyze_log(filename)


if __name__ == "__main__":
    main()