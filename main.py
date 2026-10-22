from Backend.Higherarchy import OPERATOR_PRECEDENCE, get_priority


def find_operators(expression: str) -> list[dict[str, int | str]]:
    """Find operators in an expression after removing alphabetic characters."""

    operators = [symbol for symbol, _ in OPERATOR_PRECEDENCE] # Returns a list of operators only
    characters = [character for character in expression if not character.isalpha()] # List of all none alphabetical characters
    found = []
    index = 0

    # Find each operator's index , and priority
    while index < len(characters):
        # Check longer symbols first so ** is treated as one operator.
        symbol = next(
            (
                operator
                for operator in sorted(operators, key=len, reverse=True) # Sorted so that multi-character operators are sorted first
                if characters[index:index + len(operator)] == list(operator)
            ),
            None,
        )

        if symbol is not None:
            found.append({
                "index": index,
                "symbol": symbol,
                "priority": get_priority(symbol),
            })
            index += len(symbol)
        else:
            index += 1

    return found


def main() -> None:
    expression = input("Enter an expression: ")
    operators_found = find_operators(expression)
    print(operators_found)


if __name__ == "__main__":
    main()
