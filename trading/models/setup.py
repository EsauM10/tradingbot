from trading.models.enums import Asset


class TradingSetup:
    def __init__(self, 
        asset: Asset, 
        timeframe: int, 
        money_amount: float, 
        stoploss: float, 
        stopgain: float,
        expiration: int = 0, 
        martingales:int = 0, 
        factor: float = 1.0, 
        soros: int = 0
    ):
        self.asset          = asset
        self.timeframe      = timeframe
        self.__money_amount = money_amount
        self.expiration     = expiration if(expiration > 0) else timeframe
        self.stoploss       = stoploss
        self.stopgain       = stopgain
        self.martingales    = martingales
        self.factor         = factor
        self.soros          = soros
    
    @property
    def money_amount(self):
        return self.__money_amount

    def set_money(self, money: float):
        self.__money_amount = money