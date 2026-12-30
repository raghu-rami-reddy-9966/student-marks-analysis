# Student Marks Analysis

## Goal

Analyze student marks with Python to find totals, averages, the topper, subject averages, and pass/fail results.

## Tools

- Python
- pandas
- matplotlib

## Sample Data

| student | maths | science | english |
| --- | --- | --- | --- |
| Raghu | 85 | 78 | 90 |
| Priya | 92 | 88 | 95 |
| Arun | 65 | 70 | 60 |
| Sita | 45 | 52 | 48 |
| Kiran | 76 | 82 | 74 |

## Steps

1. Install libraries: `pip install pandas matplotlib`
2. Run the script: `python marks.py`
3. Check each student's total, average, and result.
4. See the topper and subject-wise averages.
5. View the bar chart of average marks by student.

## What I Learned

- Creating a DataFrame from a dictionary
- Adding calculated columns with `sum(axis=1)` and `mean(axis=1)`
- Using `idxmax()` to find the topper
- Applying conditions with `np.where()` for Pass/Fail
- Drawing a bar chart with matplotlib

## File

- `marks.py` - student marks analysis script
