import pandas as pd


def parse_score(value: str, label: str) -> int | float:
    """Parse marks or attendance as int or float and validate 0 <= score <= 100."""
    num: int | float = float(value) if "." in value else int(value)
    if not (0 <= num <= 100):
        raise ValueError(f"{label} must be between 0 and 100, got {num}.")
    return num


def filter_and_sort_students(df: pd.DataFrame) -> pd.DataFrame:
    """Filter students with Marks >= 60 and Attendance >= 75, sorted by Marks desc then Name asc."""
    eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]
    return eligible.sort_values(by=["Marks", "Name"], ascending=[False, True]).reset_index(drop=True)


def main() -> None:
    """Read n student records, filter eligible students, and display sorted results."""
    n = int(input().strip())
    if n < 0:
        raise ValueError("n must be non-negative.")

    records = []
    for _ in range(n):
        parts = input().strip().split()
        if len(parts) != 3:
            raise ValueError("Each record must contain: name marks attendance.")
        name = parts[0]
        marks = parse_score(parts[1], "Marks")
        attendance = parse_score(parts[2], "Attendance")
        records.append({"Name": name, "Marks": marks, "Attendance": attendance})

    df = pd.DataFrame(records, columns=["Name", "Marks", "Attendance"])
    eligible = filter_and_sort_students(df)

    if eligible.empty:
        print("No Eligible Students")
    else:
        print("Eligible Students:")
        print(eligible.to_string(index=False))
        print(f"Total Eligible Students: {len(eligible)}")


if __name__ == "__main__":
    main()
