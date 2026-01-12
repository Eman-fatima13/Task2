# test_white_box.py
import pytest
from bank_app import deposit, withdraw, transfer, calculate_interest, check_loan_eligibility


# -----------------------
# White-Box Testing
# -----------------------

def test_deposit_positive_path():
    assert deposit(500, 200) == 700


def test_deposit_error_path_negative():
    with pytest.raises(ValueError) as exc:
        deposit(500, -100)
    assert str(exc.value) == "Deposit amount must be positive"


def test_deposit_error_path_zero():
    with pytest.raises(ValueError) as exc:
        deposit(500, 0)
    assert str(exc.value) == "Deposit amount must be positive"


def test_withdraw_success_path():
    assert withdraw(1000, 400) == 600


def test_withdraw_error_negative_amount():
    with pytest.raises(ValueError) as exc:
        withdraw(1000, -50)
    assert str(exc.value) == "Withdraw amount must be positive"


def test_withdraw_error_zero_amount():
    with pytest.raises(ValueError) as exc:
        withdraw(1000, 0)
    assert str(exc.value) == "Withdraw amount must be positive"


def test_withdraw_error_insufficient_balance():
    with pytest.raises(ValueError) as exc:
        withdraw(1000, 1001)
    assert str(exc.value) == "Insufficient balance"


def test_transfer_both_success_path():
    from_bal, to_bal = transfer(5000, 2000, 1500)
    assert from_bal == 3500
    assert to_bal == 3500


def test_transfer_error_negative_amount():
    with pytest.raises(ValueError) as exc:
        transfer(5000, 2000, -100)
    assert str(exc.value) == "Transfer amount must be positive"


def test_transfer_error_zero_amount():
    with pytest.raises(ValueError) as exc:
        transfer(5000, 2000, 0)
    assert str(exc.value) == "Transfer amount must be positive"


def test_transfer_error_insufficient_funds():
    with pytest.raises(ValueError) as exc:
        transfer(1000, 5000, 1501)
    assert str(exc.value) == "Insufficient balance to transfer"


def test_calculate_interest_positive_balance_positive_rate():
    assert calculate_interest(10000, 6, 2) == pytest.approx(11236.0, 0.0001)


def test_calculate_interest_zero_balance():
    assert calculate_interest(0, 10, 5) == 0.0


def test_calculate_interest_zero_rate():
    assert calculate_interest(5000, 0, 10) == 5000.0


def test_calculate_interest_negative_balance_error():
    with pytest.raises(ValueError) as exc:
        calculate_interest(-100, 5, 3)
    assert str(exc.value) == "Balance cannot be negative"


def test_calculate_interest_negative_rate_error():
    with pytest.raises(ValueError) as exc:
        calculate_interest(10000, -2, 5)
    assert str(exc.value) == "Rate cannot be negative"


# Boundary + condition coverage for loan eligibility
@pytest.mark.parametrize("balance, credit_score, expected", [
    (5000.01, 700, True),      # just above both thresholds
    (5000, 700, False),         # balance exactly 5000 → False
    (10000, 699, False),        # credit score just below
    (4999.99, 850, False),      # balance just below
])
def test_loan_eligibility_boundary_conditions(balance, credit_score, expected):
    assert check_loan_eligibility(balance, credit_score) == expected