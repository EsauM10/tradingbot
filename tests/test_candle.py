import time
import datetime
from pytest import MonkeyPatch

from trading.models.candle import Candle
from trading.models.enums import Color

year = datetime.datetime.now().year
start_time = datetime.datetime(year=year, month=1, day=1, hour=18)
end_time   = start_time + datetime.timedelta(minutes=5)


def test_should_calculate_expiration_time_when_candle_close_time_is_in_the_future(monkeypatch: MonkeyPatch):     
    candle = Candle(
        id=0, open=1.000012, close=1.000018, high=1.000018, low=1.000012, volume=15, 
        start_time=start_time, end_time=end_time)

    for minutes in range(1, 5):
        monkeypatch.setattr(time, 'time', lambda : end_time.timestamp() - minutes * 60)
        expiration_in_minutes = candle.get_remaining_time_until_close()
        assert expiration_in_minutes == minutes


def test_should_return_1_minute_when_time_difference_is_lower_than_60_seconds(monkeypatch: MonkeyPatch):
    candle = Candle(
        id=0, open=1.000012, close=1.000018, high=1.000018, low=1.000012, volume=15, 
        start_time=start_time, end_time=end_time)

    for seconds in range(1, 60):
        monkeypatch.setattr(time, 'time', lambda : end_time.timestamp() - seconds)
        expiration_in_minutes = candle.get_remaining_time_until_close()
        assert expiration_in_minutes == 1


def test_should_return_zero_when_time_difference_is_zero(monkeypatch: MonkeyPatch):
    candle = Candle(
        id=0, open=1.000012, close=1.000018, high=1.000018, low=1.000012, volume=15, 
        start_time=start_time, end_time=end_time)

    monkeypatch.setattr(time, 'time', lambda : end_time.timestamp())
    expiration_in_minutes = candle.get_remaining_time_until_close()
    assert expiration_in_minutes == 0


def test_should_calculate_expiration_time_when_candle_close_time_is_in_the_past(monkeypatch: MonkeyPatch): 
    candle = Candle(
        id=0, open=1.000012, close=1.000018, high=1.000018, low=1.000012, volume=15, 
        start_time=start_time, end_time=end_time)

    for minutes in range(1, 5):
        monkeypatch.setattr(time, 'time', lambda : end_time.timestamp() + minutes * 60)
        expiration_in_minutes = candle.get_remaining_time_until_close()
        assert expiration_in_minutes == -minutes


def test_should_return_green_color_when_close_price_is_greater_than_open_price():
    candle = Candle(
        id=0, open=1.000012, close=1.000018, high=1.000018, low=1.000012, volume=15, 
        start_time=start_time, end_time=end_time)
    assert candle.color == Color.GREEN


def test_should_return_red_color_when_close_price_is_lower_than_open_price():
    candle = Candle(
        id=0, open=1.000018, close=1.000012, high=1.000018, low=1.000012, volume=15, 
        start_time=start_time, end_time=end_time)
    assert candle.color == Color.RED


def test_should_return_grey_color_when_close_price_is_equal_to_open_price():
    candle = Candle(
        id=0, open=1.000018, close=1.000018, high=1.000018, low=1.000012, volume=15, 
        start_time=start_time, end_time=end_time)
    assert candle.color == Color.GREY