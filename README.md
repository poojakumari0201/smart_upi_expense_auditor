# Smart UPI Expense & Split Auditor

A command-line Python project built using core fundamentals—**comments, variables, data types, and operators**—to track monthly budget status, flag high category spends, and split expenses safely.

## Project Aim
Many beginner Python projects stop at basic calculators or static scripts. This CLI tool models a practical budget and expense-splitting check where users input their monthly budget, category-wise spends (`Rent`, `Food`, `Travel`), and group size to get an instant summary report.

## Python Concepts Covered
- **Comments:** Section headers and logic notes explaining why checks are performed.
- **Variables:** Meaningful names (`monthly_budget`, `rent_spend`, `food_spend`, `travel_spend`, `total_spend`, `remaining_budget`, `need_attention`).
- **Data Types:** `float` for amounts, `int` for group count, and `bool` for budget and alert flags.
- **Operators:**
  - *Arithmetic:* `+`, `-`, `/`, `//`, `%` (along with `abs()` to handle negative inputs)
  - *Comparison:* `>=`, `>`, `<=` for budget and category thresholds
  - *Logical:* `or` to trigger smart attention alerts

## How to Run
1. Clone or download the repository.
2. Run the Python file from your terminal or VS Code:
   ```bash
   python upi_expense_auditor.py
   ```
3. Enter your monthly budget, category expenses, and number of people when prompted.

## Sample Output

```text
--- Expense & Split Summary ---
Monthly Budget: 40000.0
Rent Expense: 15000.0
Food Expense: 8000.0
Travel Expense: 4000.0
Total Expense: 27000.0
Remaining Budget: 13000.0
Over Budget: False
High Food Spend Alert: True
High Travel Spend Alert: True
Smart Alert Triggered: True
Exact Share Per Person: 6750.0
Whole Rupees Per Person: 6750.0
Remaining Amount: 0.0
```
