class StopLossReached(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(f'[tradingbot]: {message}')

class StopGainReached(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(f'[tradingbot]: {message}')

class StopTradingBot(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(f'[tradingbot]: {message if(message != "") else "Stopped"}')

class TransactionCanceled(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(f'[tradingbot]: {message}')

class HoldAction(Exception):
    pass