# FPL20: Pandas Filtering and Sorting

A Python program using Pandas to filter and sort student records stored in a `DataFrame`.

## Eligibility & Sorting Rules
- Each student record contains `Name`, `Marks`, and `Attendance` percentage (`0` to `100`).
- A student is **eligible** when `Marks >= 60` and `Attendance >= 75`.
- Eligible records are sorted by:
  1. `Marks` in descending order
  2. `Name` alphabetically (ascending) when marks are tied
- Displays `No Eligible Students` if no student qualifies.

## Usage

```bash
pip install -r requirements.txt
python student_eligibility.py
```

## Sample Input / Output Pairs

### Sample 1 (Eligible students)
**Input:**
```text
5
Aarav 78 82
Diya 59 90
Rohan 91 75
Meera 85 74
Kabir 60 80
```

**Output:**
```text
Eligible Students:
 Name  Marks  Attendance
Rohan     91          75
Aarav     78          82
Kabir     60          80
Total Eligible Students: 3
```

### Sample 2 (No eligible students)
**Input:**
```text
3
Ananya 55 88
Vikram 72 70
Neha 40 60
```

**Output:**
```text
No Eligible Students
```

### Sample 3 (Tied marks sorted alphabetically by name)
**Input:**
```text
4
Zoya 88 90
Aman 88 80
Karan 95 85
Bhavna 88 75
```

**Output:**
```text
Eligible Students:
  Name  Marks  Attendance
 Karan     95          85
  Aman     88          80
Bhavna     88          75
  Zoya     88          90
Total Eligible Students: 4
```
