from enum import Enum, auto

class Action(Enum):
    BUY = auto()
    SELL = auto()
    HOLD = auto()

class Color(Enum):
    GREEN = 'green'
    RED   = 'red'
    GREY  = 'grey'