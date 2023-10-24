from enum import Enum, auto
from typing import Literal

class Action(Enum):
    BUY = auto()
    SELL = auto()
    HOLD = auto()

class Color(Enum):
    GREEN = 'green'
    RED   = 'red'
    GREY  = 'grey'

Asset = Literal[
    'AUDCAD', 
    'AUDCAD-OTC',
    'AUDCHF', 
    'AUDJPY', 
    'AUDNZD', 
    'AUDUSD', 
    'CADCHF', 
    'CADJPY', 
    'CHFJPY', 
    'EURAUD', 
    'EURCAD', 
    'EURCHF', 
    'EURGBP', 
    'EURGBP-OTC', 
    'EURJPY', 
    'EURJPY-OTC', 
    'EURNZD', 
    'EURUSD', 
    'EURUSD-OTC', 
    'GBPAUD', 
    'GBPCAD', 
    'GBPCHF', 
    'GBPJPY', 
    'GBPJPY-OTC', 
    'GBPNZD', 
    'GBPUSD', 
    'GBPUSD-OTC', 
    'NZDCAD', 
    'NZDCHF', 
    'NZDJPY', 
    'NZDUSD', 
    'NZDUSD-OTC', 
    'USDCAD', 
    'USDCHF', 
    'USDCHF-OTC', 
    'USDJPY', 
    'USDJPY-OTC'
]
