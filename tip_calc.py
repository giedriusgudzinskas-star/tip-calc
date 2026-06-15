def calculate_tip(bill, percent):
    """Calculate tip amount and total for a given bill."""
    tip = bill * (percent / 100)
    total = bill + tip
    return tip, total


def main():
    bill = float(input("Enter bill amount: $"))
    percent = float(input("Enter tip percentage: "))
    tip, total = calculate_tip(bill, percent)
    print(f"Tip:   ${tip:.2f}")
    print(f"Total: ${total:.2f}")


if __name__ == "__main__":
    main()
