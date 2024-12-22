import pytest
from unittest.mock import Mock

from bankAccount import BankAccount

@pytest.fixture
def default_account():
    return BankAccount("John Doe", 100)

def test_deposit_positive_amount(default_account):
    assert default_account.deposit(50) == 150

def test_deposit_negative_amount(default_account):
    with pytest.raises(ValueError, match="Deposit amount must be positive"):
        default_account.deposit(-10)

def test_withdraw_sufficient_funds(default_account):
    assert default_account.withdraw(50) == 50

def test_withdraw_insufficient_funds(default_account):
    with pytest.raises(ValueError, match="Insufficient funds"):
        default_account.withdraw(150)

def test_get_balance(default_account):
    assert default_account.get_balance() == 100

@pytest.mark.parametrize("initial_balance, deposit_amount, expected_balance", [
    (0, 50, 50),
    (100, 100, 200),
    (200, 0, 200),  # Edge case: zero deposit
])
def test_deposit_parametrized(initial_balance, deposit_amount, expected_balance):
    account = BankAccount("John Doe", initial_balance)
    if deposit_amount <= 0:
        with pytest.raises(ValueError):
            account.deposit(deposit_amount)
    else:
        assert account.deposit(deposit_amount) == expected_balance

def test_mocking_withdraw():
    mock_account = Mock(spec=BankAccount)
    mock_account.withdraw.return_value = 50
    assert mock_account.withdraw(50) == 50
    mock_account.withdraw.assert_called_once_with(50)
