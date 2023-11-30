import time
from typing import Callable
from trading.logger import TradingLogger
from trading.models import Action, Transaction, TradingSetup
from trading.exceptions import HoldAction, StopLossReached, StopGainReached, TransactionCanceled, StopTradingBot
from trading.exchanges import Exchange
from trading.recovery import Martingale, RecoveryStrategy, Soros
from trading.strategies import TradingStrategy

logger = TradingLogger.instance()

class TradingBot:
    def __init__(self, 
        exchange: Exchange, 
        setup: TradingSetup, 
        strategy: TradingStrategy,
        on_stop: 'Callable[[], None] | None' = None
    ):
        self.exchange      = exchange
        self.setup         = setup
        self.strategy      = strategy
        self.on_stop       = on_stop
        self.time_interval = 0.05
        self._running      = False
        self._profit       = 0.0

    @property
    def profit(self):
        return self._profit

    def repeat_transaction(self, transaction: Transaction, recovery: RecoveryStrategy):
        initial_amount = self.setup.money_amount
        
        for level in range(recovery.count):
            logger.info(f'[{self.setup.asset}]: {recovery} {level+1}')
            money_amount = recovery.calculate(self.setup, transaction)
            self.setup.set_money(money_amount)
             
            transaction = self.perform_transaction(transaction.action)
            self.update_profit(transaction)
            self.verify_if_should_stop()

            if(recovery.should_stop(transaction)): break
        self.setup.set_money(initial_amount)
    

    def do_martingale(self, transaction: Transaction):
        martingale = Martingale(count=self.setup.martingales)
        self.repeat_transaction(transaction, recovery=martingale)

    def do_soros(self, transaction: Transaction):
        soros = Soros(count=self.setup.soros)
        self.repeat_transaction(transaction, recovery=soros)


    def perform_transaction(self, action: Action) -> Transaction:
        asset      = self.setup.asset
        amount     = self.setup.money_amount
        expiration = self.setup.expiration
        timeframe  = self.setup.timeframe

        if(action == Action.HOLD):
            raise HoldAction()
        
        transaction = self.exchange.buy(asset, expiration, amount, action)
        logger.info(f'Transação iniciada: direction={action.name}, expiration={expiration}min, timeframe=M{timeframe}, value={amount}')
        self.exchange.wait(transaction)
        logger.info(f'Transação finalizada: profit={transaction.profit} status={transaction.status}')
        return transaction


    def update_profit(self, transaction: Transaction):
        self._profit += transaction.profit
    
    def should_do_martingale(self, transaction: Transaction) -> bool:
        return transaction.profit < 0 and self.setup.martingales > 0
    
    def should_do_soros(self, transaction: Transaction) -> bool:
        return transaction.profit > 0 and self.setup.soros > 0

    def stoploss_was_reached(self) -> bool:
        return self.profit <= -self.setup.stoploss
    
    def stopgain_was_reached(self) -> bool:
        return self.profit >= self.setup.stopgain

    def verify_if_should_stop(self):
        if(self.stoploss_was_reached()): 
            raise StopLossReached(f'Stop Loss de $ {self.setup.stoploss} atingido')
        if(self.stopgain_was_reached()):
            raise StopGainReached(f'Take profit de $ {self.setup.stopgain} atingido ')

    def stop(self):
        self._running = False
        if(self.on_stop is not None):
            self.on_stop()

    def run(self):
        asset          = self.setup.asset
        timeframe      = self.setup.timeframe
        candles_amount = self.strategy.candles_amount
        self._running  = True

        while self._running:
            try:  
                candles     = self.exchange.get_candles(asset, timeframe, candles_amount, timestamp=time.time())
                action      = self.strategy.evaluate(candles=candles)
                transaction = self.perform_transaction(action=action)
                
                self.update_profit(transaction)
                self.verify_if_should_stop()

                if(self.should_do_soros(transaction)):
                    self.do_soros(transaction)
                elif(self.should_do_martingale(transaction)):
                    self.do_martingale(transaction)
                
            except HoldAction as ex:
                if(f'{ex}' != ''):
                    logger.info(f'{ex}')
            except (StopGainReached, StopLossReached, StopTradingBot, TransactionCanceled) as ex:
                logger.info(f'{ex}')
                self.stop()
                
            time.sleep(self.time_interval)
