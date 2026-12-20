from mini_judge import JUDGES, Case, Verdict

CASES = [
    Case("2 3\n", "5"),
    Case("10 20\n", "30"),
]


def read_code() -> str:
    print("Enter your code (type END or press Enter on an empty line to submit):")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip() == "END" or (line == "" and lines):
            break
        lines.append(line)
    return "\n".join(lines)


def main() -> None:
    languages = list(JUDGES.keys())
    print("=== Mini Online Judge ===")
    print("Problem: Read two integers and print their sum.")
    for idx, name in enumerate(languages, 1):
        print(f"  {idx}. {name}")

    while True:
        choice = input("\nChoose language (1/2 or name, 'q' to quit): ").strip().lower()
        if not choice:
            continue
        if choice == "q":
            print("Bye!")
            break
        if choice.isdigit() and 1 <= int(choice) <= len(languages):
            lang = languages[int(choice) - 1]
        elif choice in JUDGES:
            lang = choice
        else:
            print(f"Unsupported language: {choice!r}")
            continue

        code = read_code()
        if not code.strip():
            print("No code entered.")
            continue

        judge = JUDGES[lang](timeout=2.0)
        results = judge.submit(code, CASES)

        print("\n--- Results ---")
        for i, r in enumerate(results, 1):
            extra = f" ({r.detail})" if r.detail else ""
            print(f"Test {i}: {r.verdict.value} [{r.time_ms}ms]{extra}")

        ok = all(r.verdict is Verdict.ACCEPTED for r in results)
        print("Final:", "ACCEPTED" if ok else "FAILED")


if __name__ == "__main__":
    main()
