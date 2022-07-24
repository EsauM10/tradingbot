import pytest
from datetime import datetime

from trading.exceptions import StopTradingBot
from trading.strategies.prices import PriceAlert, PriceMonitorStrategy
from trading.models import Action, Candle

start_time = datetime.now()
end_time   = start_time

candles = [
    Candle(
        id=0,
        open=0.988500, 
        close=0.988600, 
        high=0.988615, 
        low=0.988547, 
        volume=15, 
        start_time=start_time, 
        end_time=end_time
    )
]

def test_should_raises_an_exception_when_alerts_is_empty():
    strategy = PriceMonitorStrategy(alerts=[])
    with pytest.raises(StopTradingBot):
        strategy.evaluate(candles=candles)

def test_should_hold_if_the_price_not_is_reached():
    strategy = PriceMonitorStrategy(
        alerts=[
            PriceAlert(price=0.988400, action=Action.BUY),
        ]
    )
    result = strategy.evaluate(candles=candles)
    assert result == Action.HOLD


def test_should_buy_if_the_price_is_reached():
    strategy = PriceMonitorStrategy(
        alerts=[
            PriceAlert(price=0.988600, action=Action.BUY),
        ]
    )
    result = strategy.evaluate(candles=candles)
    assert result == Action.BUY


def test_should_sell_if_the_price_is_reached():
    strategy = PriceMonitorStrategy(
        alerts=[
            PriceAlert(price=0.988650, action=Action.SELL),
            PriceAlert(price=0.988590, action=Action.SELL),
            PriceAlert(price=0.988500, action=Action.BUY),
        ]
    )
    result = strategy.evaluate(candles=candles)
    assert result == Action.SELL


def test_should_purchase_the_correct_price_alert():
    target_price = PriceAlert(price=0.988590, action=Action.SELL)
    strategy = PriceMonitorStrategy(
        alerts=[
            PriceAlert(price=0.988650, action=Action.SELL),
            target_price,
            PriceAlert(price=0.988500, action=Action.BUY),
        ]
    )
    strategy.evaluate(candles=candles)
    with pytest.raises(ValueError):
        strategy.alerts.index(target_price)
    

