from datetime import datetime
import math
import time
from trading.models import Color

class Candle:
    def __init__(self, 
        id: int, 
        open: float, 
        close: float, 
        high: float, 
        low: float, 
        volume: int, 
        start_time: datetime, 
        end_time: datetime
    ):
        self.id     = id
        self.open   = open
        self.close  = close
        self.high   = high
        self.low    = low
        self.volume = volume
        self.start_time = start_time
        self.end_time = end_time
    
    def get_remaining_time_until_close(self) -> int:
        time_difference = self.end_time.timestamp() - time.time()
        return math.ceil(time_difference / 60)
    
    @property
    def color(self) -> Color:
        if(self.close > self.open): return Color.GREEN
        if(self.close < self.open): return Color.RED
        return Color.GREY

    def __repr__(self) -> str:
        start = self.start_time.strftime('%H:%M')
        end   = self.end_time.strftime('%H:%M')
        return f'Candle(color={self.color.value}, start={start}, end={end})'

    @property
    def to_dict(self):
        return {
            'open': self.open,
            'close': self.close,
            'high': self.high,
            'low': self.low,
            'volume': self.volume,
            'start_time': self.start_time,
            'end_time': self.end_time
        }
    
    def __eq__(self, other: object) -> bool:
        if(not isinstance(other, Candle)): return False
        return other.id == self.id