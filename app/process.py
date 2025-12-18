import json

def main():
    numbers = []

    with open("/app/input.txt") as f:
        for line in f:
            line = line.strip()
            if line == "":
                continue
            numbers.append(int(line))

    count = len(numbers)
    total = sum(numbers)

    if count == 0:
        average = 0.00
    else:
        average = round(total / count, 2)

    output = {
        "count": count,
        "sum": total,
        "average": average
    }

    with open("/app/output.json", "w") as f:
        json.dump(output, f)

if __name__ == "__main__":
    main()
