from datetime import datetime
from typing import Any, Literal
import iqoptionapi.constants as OP_code
from trading.exchanges.decorators import IQOptionAPIDecorator
from trading.models import Action, Candle, Transaction
from trading.exceptions import TransactionCanceled
from trading.exchanges import Exchange

AccountMode  = Literal['REAL', 'PRACTICE']
AssetOption  = Literal['binary', 'turbo']
FilterOption = Literal['all', 'open']

class IQOptionExchange(Exchange):
    def __init__(self, email: str, password: str) -> None:
        self.api = IQOptionAPIDecorator(email, password)


    def balance(self) -> float:
        return self.api.get_balance()  # type: ignore

    def change_account(self, mode: AccountMode):
        self.api.change_balance(mode)

    def connect(self) -> bool:
        status, reason = self.api.connect()
        if(not status): raise Exception(f'{reason}')
        return True

    def buy(self, asset:str, expiration:int, amount:float, action: Action) -> Transaction:
        direction  = 'call' if(action == Action.BUY) else 'put'
        status, id = self.api.buy(amount, asset, direction, expiration)

        if(not status): 
            raise TransactionCanceled('Ativo/Timeframe não disponível\n')
        
        return Transaction(
            id=id, # type: ignore
            asset=asset, 
            expiration_time=expiration, 
            money_amount=amount, 
            action=action)
    

    def get_candles(self, asset:str, timeframe:int, candles_amount:int, timestamp:float) -> list[Candle]:
        if(candles_amount <= 0): return []
        if(candles_amount > 1000): 
            raise Exception('O número máximo de candles permitidos é 1000')

        data = self.api.get_candles(asset, timeframe*60, candles_amount, timestamp)
        return [self.__format_candle(candle) for candle in data] # type: ignore


    def get_open_assets(self, option: AssetOption, filter: FilterOption = 'all') -> list[dict[str, Any]]:
        assets = []
        data = self.api.get_all_init_v2()
        actives: dict[str, dict[str, Any]] = data[option]['actives']
        groups: dict[str, str] = data.get('groups') or {}

        for active in actives.values():
            ticker: str = active['ticker']
            is_otc = active.get('provider') == 'OTC'
            # The regular and the OTC version of an asset share the same ticker,
            # so the OTC one gets the '-OTC' suffix (same convention as constants.ACTIVES).
            name = f'{ticker}-OTC' if(is_otc and not ticker.endswith('-OTC')) else ticker

            # iqoptionapi.constants.ACTIVES is outdated; register each asset id so
            # get_candles/buy can resolve names that are missing from it.
            OP_code.ACTIVES[name] = int(active['id'])

            is_open = False if(not active['enabled']) else not active['is_suspended']
            group = str(groups.get(str(active.get('group_id')), '')).removeprefix('front.')
            asset_data = {
                'name': name,
                'ticker': ticker,
                'otc': is_otc,
                'open': is_open,
                'schedule': active['schedule'],
                'group': group,  # e.g. 'forex', 'crypto currencies', 'indices'
            }
            
            if(filter == 'open' and is_open):
                assets.append(asset_data)
            elif(filter == 'all'):
                assets.append(asset_data)
        return assets

    
    def wait(self, transaction: Transaction) -> Transaction:
        result, profit = self.api.check_win_v4(transaction.id)
        transaction.status = result
        transaction.profit = round(float(profit), 2)
        return transaction

    
    def __format_candle(self, candle: dict) -> Candle:
        return Candle(
            id     = candle['id'],
            open   = candle['open'],
            close  = candle['close'],
            high   = candle['max'],
            low    = candle['min'],
            volume = candle['volume'],
            start_time = datetime.fromtimestamp(candle['from']),
            end_time   = datetime.fromtimestamp(candle['to'])
        ) 