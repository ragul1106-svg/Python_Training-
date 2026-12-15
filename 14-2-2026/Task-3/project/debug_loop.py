"""Sample script to practice VS Code debugging with a breakpoint inside a loop."""


def calculate_bonuses(salaries: list[int], rate: float = 0.10) -> list[float]:
    bonuses = []
    for index, salary in enumerate(salaries):
        # Set a breakpoint on the next line in VS Code (F9) and press F5 to debug
        bonus = salary * rate
        bonuses.append(bonus)
        print(f"Employee #{index + 1}: salary={salary}, bonus={bonus:.2f}")
    return bonuses


if __name__ == "__main__":
    sample_salaries = [75000, 58000, 82000, 52000, 61000]
    result = calculate_bonuses(sample_salaries)
    print("All bonuses:", result)
