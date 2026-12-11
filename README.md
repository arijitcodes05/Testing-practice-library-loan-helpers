# Testing practice: library-loan helpers

## How to run the tests

From this folder, run exactly:

```text
python -m unittest -v
```

The module uses only Python's standard library. The initial supplied run in `Starter-Backup` used this command and passed both original example tests. The completed suite was run with the same command; its captured terminal output is in `outputs/final-test-output.txt`.

## Tests I added

- `test_member_with_two_loans_can_borrow`: verifies the below-limit boundary, `can_borrow(2) is True`.
- `test_member_with_three_loans_cannot_borrow`: verifies the limit boundary, `can_borrow(3) is False`.
- `test_late_return_reports_whole_days_after_due_date`: verifies that a return three days after the due date reports 3.
- `test_on_time_return_reports_zero_days_late`: verifies a return on the due date reports 0.
- `test_early_return_reports_zero_days_late`: verifies an early return also reports 0.
- `test_negative_loan_count_raises_value_error`: verifies `can_borrow(-1)` raises `ValueError`.

The two supplied tests for `due_date` and `shelf_code` remain unchanged.

## The bug I found

- First failing test: `test_member_with_three_loans_cannot_borrow`.
- It expected `can_borrow(3)` to return `False`, but the original implementation returned `True`. The captured pre-fix output is in `outputs/failing-test-output.txt`.
- Incorrect line: `return current_loans <= MAX_LOANS` in `can_borrow`.
- The docstring says a member may hold at most `MAX_LOANS` books. Since `can_borrow` asks whether one more book can be borrowed, someone who already holds 3 would then hold 4, exceeding that maximum. The inclusive comparison incorrectly allowed this.
- Correction: changed the comparison to `return current_loans < MAX_LOANS`. The tests and other functions were left intact.

## Final result

All 8 tests pass. The final captured run ends with `Ran 8 tests in 0.001s` and `OK` in `outputs/final-test-output.txt`.

## What I learned

A boundary test can expose a logic error that ordinary cases miss. Reading the docstring carefully helped distinguish the current count from the count after borrowing one more book.
