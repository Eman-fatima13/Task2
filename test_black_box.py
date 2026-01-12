# test_black_box.py
import pytest
from bank_app import deposit, withdraw, transfer, calculate_interest, check_loan_eligibility


# ── Deposit ───────────────────────────────────────────────────────────────

@pytest.mark.parametrize("initial, amount, expected", [
    (1000, 100, 1100),
    (500, 0.01, 500.01),
    (0, 500, 500),
])
def test_deposit_positive_amount(initial, amount, expected):
    assert deposit(initial, amount) == expected


@pytest.mark.parametrize("initial, amount, error_msg", [
    (1000, 0, "Deposit amount must be positive"),
    (1000, -50, "Deposit amount must be positive"),
    (1000, -0.01, "Deposit amount must be positive"),
])
def test_deposit_invalid_amount(initial, amount, error_msg):
    with pytest.raises(ValueError, match=error_msg):
        deposit(initial, amount)


# ── Withdraw ──────────────────────────────────────────────────────────────

@pytest.mark.parametrize("initial, amount, expected", [
    (1000, 300, 700),
    (1000, 1000, 0),
    (500.5, 200.25, 300.25),
])
def test_withdraw_valid(initial, amount, expected):
    assert withdraw(initial, amount) == expected


@pytest.mark.parametrize("initial, amount, error_msg", [
    (1000, 0, "Withdraw amount must be positive"),
    (1000, -100, "Withdraw amount must be positive"),
    (1000, 1001, "Insufficient balance"),
    (500, 500.01, "Insufficient balance"),
])
def test_withdraw_invalid(initial, amount, error_msg):
    with pytest.raises(ValueError, match=error_msg):
        withdraw(initial, amount)


# ── Transfer ──────────────────────────────────────────────────────────────

@pytest.mark.parametrize("from_bal, to_bal, amount, exp_from, exp_to", [
    (2000, 500, 800, 1200, 1300),
    (1000, 0, 1000, 0, 1000),
    (500.5, 200.75, 300.25, 200.25, 501.0),
])
def test_transfer_success(from_bal, to_bal, amount, exp_from, exp_to):
    new_from, new_to = transfer(from_bal, to_bal, amount)
    assert new_from == exp_from
    assert new_to == exp_to


@pytest.mark.parametrize("from_bal, to_bal, amount, error_msg", [
    (2000, 500, 0, "Transfer amount must be positive"),
    (2000, 500, -100, "Transfer amount must be positive"),
    (800, 5000, 801, "Insufficient balance to transfer"),
])
def test_transfer_invalid(from_bal, to_bal, amount, error_msg):
    with pytest.raises(ValueError, match=error_msg):
        transfer(from_bal, to_bal, amount)


# ── Calculate Interest ────────────────────────────────────────────────────

@pytest.mark.parametrize("balance, rate, years, expected", [
    (1000, 5, 1, 1050.0),
    (1000, 5, 2, 1102.5),
    (10000, 0, 5, 10000.0),
    (0, 10, 10, 0.0),
    (5000, 3.5, 3, 5559.78125),  # exact value
])
def test_calculate_interest_valid(balance, rate, years, expected):
    result = calculate_interest(balance, rate, years)
    assert pytest.approx(result, abs=0.00001) == expected


@pytest.mark.parametrize("balance, rate, years, error_msg", [
    (-100, 5, 3, "Balance cannot be negative"),
    (5000, -2, 5, "Rate cannot be negative"),
])
def test_calculate_interest_invalid(balance, rate, years, error_msg):
    with pytest.raises(ValueError, match=error_msg):
        calculate_interest(balance, rate, years)


# ── Loan Eligibility ──────────────────────────────────────────────────────

@pytest.mark.parametrize("balance, credit_score, expected", [
    (5001, 700, True),
    (10000, 750, True),
    (5000, 700, False),     # balance exactly 5000 → False
    (6000, 699, False),     # credit score just below
    (4999, 800, False),     # balance just below
    (3000, 650, False),
])
def test_check_loan_eligibility(balance, credit_score, expected):
    assert check_loan_eligibility(balance, credit_score) == expected