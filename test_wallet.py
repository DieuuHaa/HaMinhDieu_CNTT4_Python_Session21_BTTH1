import pytest
from btth1 import (
    Wallet,
    InsufficientBalanceError,
    InvalidAmountError,
)

class TestWallet:
    def setup_method(self):
        self.wallet = Wallet()

    def test_deposit_success(self):
        assert self.wallet.balance == 0.0
        new_balance = self.wallet.deposit(500000)
        assert new_balance == 500000
        assert self.wallet.balance == 500000

    def test_transfer_insufficient_balance(self):
        self.wallet.deposit(300000)
        with pytest.raises(InsufficientBalanceError):
            self.wallet.transfer("0987654321", 500000)
        assert self.wallet.balance == 300000

    def test_invalid_amount(self):
        with pytest.raises(InvalidAmountError):
            self.wallet.deposit(-100000)
        with pytest.raises(InvalidAmountError):
            self.wallet.transfer("0987654321", 0)

if __name__ == "__main__":
    pytest.main()