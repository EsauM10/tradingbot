import logging
import time

import iqoptionapi.stable_api as iqoptionapi
import iqoptionapi.constants as OP_code

class IQOptionAPIDecorator(iqoptionapi.IQ_Option):
    def check_win_v4(self, id_number):
        while True:
            try:
                if self.api.socket_option_closed[id_number] != None:
                    break
            except:
                pass
            time.sleep(0.5)
        x = self.api.socket_option_closed[id_number]
        return x['msg']['win'], (0 if x['msg']['win'] == 'equal' else float(x['msg']['sum']) * -1 if x['msg']['win'] == 'loose' else float(x['msg']['win_amount']) - float(x['msg']['sum']))


    def get_candles(self, ACTIVES: str, interval: int, count: int, endtime: float):
        self.api.candles.candles_data = None
        while True:
            try:
                if(ACTIVES not in OP_code.ACTIVES):
                    print(f'Asset {ACTIVES} not found on constants')
                    break
                self.api.getcandles(
                    OP_code.ACTIVES[ACTIVES], interval, count, endtime)
                while self.check_connect and self.api.candles.candles_data == None:
                    time.sleep(0.05)
                if self.api.candles.candles_data != None:
                    break
            except:
                logging.error('**error** get_candles need reconnect')
                self.connect()
        return self.api.candles.candles_data
