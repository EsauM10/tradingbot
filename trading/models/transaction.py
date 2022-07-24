from trading.models import Action


class Transaction:
    def __init__(self, id: int, asset: str, expiration_time: int, money_amount: float, action: Action) -> None:
        self.id              = id
        self.asset           = asset
        self.expiration_time = expiration_time
        self.money_amount    = money_amount
        self.action          = action
        self.status          = 'uncompleted'
        self.profit          = 0.0
    
    @property
    def is_completed(self) -> bool:
        return self.status != 'uncompleted'
    
    def __str__(self) -> str:
        return f'<status={self.status}, profit={self.profit}>'