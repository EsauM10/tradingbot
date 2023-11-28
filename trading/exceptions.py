class StopLossReached(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)

class StopGainReached(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)

class StopTradingBot(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message if(message != "") else 'Execução interrompida')

class TransactionCanceled(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)

class HoldAction(Exception):
    pass